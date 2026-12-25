"""Helpers shared by every requirement test.

Each test file under Tests/ checks one requirement from
Documentation/Requirements/srs.md. The helpers here do the dull parts
(making users of each account type, building an instrument file, making
runs), so that a test reads as the acceptance criterion it checks.

Import it with ``import support`` and call, for example,
``support.make_user("ada", support.STUDENT)``.
"""
import datetime
import functools
import os
import re
import shutil
import tempfile
import unittest

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialApp
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.contrib.sites.models import Site
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.utils import timezone
from django.utils.html import escape

from cdspec.models import SpecRun

# The three account types of REQ-008.
PUBLIC = "Public"
STUDENT = "Student"
ADMINISTRATOR = "Administrator"

# What a Student may do, as REQ-008 describes it. On the live site an account
# type is a "group" that an administrator sets up by hand in the
# administration site; the tests build the same groups here, so they test the
# site's rules and not whatever groups one database happens to hold.
STUDENT_PERMISSIONS = ("can_view_student", "can_upload")
ADMINISTRATOR_PERMISSIONS = ("can_view_student", "can_view_all", "can_upload", "can_edit", "can_delete")

# Uploaded files go to a temporary directory, never to the project's own.
MEDIA_ROOT = tempfile.mkdtemp(prefix="cdspec-tests-")


@override_settings(MEDIA_ROOT=MEDIA_ROOT)
class RequirementTest(TestCase):
    """Base class for every requirement test.

    Django gives each test an empty database. Before each test we add the
    three things the site expects to find in it:

    * the "site" record the settings name (SITE_ID), which the account pages
      use when they write an email;
    * a stand-in for the Google sign-in set-up, so that the sign-in page can
      draw its Google button (no test ever talks to Google);
    * the Student and Administrator account types.
    """

    def setUp(self):
        super().setUp()
        prepare_database()

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        # Remove the files the tests uploaded.
        shutil.rmtree(os.path.join(MEDIA_ROOT, "cdspecruns"), ignore_errors=True)

    # Django's own assertContains prints the whole page when it fails. These
    # three say what was looked for, in one line. A page writes some
    # characters in a coded form (an apostrophe becomes &#x27;), so the first
    # two look for the text both as you wrote it and in that form.

    def assertPageHas(self, response, text):
        """Fail unless the page contains this text."""
        page = page_text(response)
        if text not in page and escape(text) not in page:
            self.fail("The page at %s does not contain %r" % (response.request["PATH_INFO"], text))

    def assertPageLacks(self, response, text):
        """Fail if the page contains this text."""
        page = page_text(response)
        if text in page or escape(text) in page:
            self.fail("The page at %s contains %r, and should not" % (response.request["PATH_INFO"], text))

    def assertPageMatches(self, response, pattern):
        """Fail unless the page matches this regular expression."""
        if not re.search(pattern, page_text(response)):
            self.fail("Nothing on the page at %s matches %r" % (response.request["PATH_INFO"], pattern))


def prepare_database():
    """Put into an empty database the three things every test needs (see
    RequirementTest). The browser tests in Tests/Browser call this too."""
    cache.clear()
    site, created = Site.objects.get_or_create(
        pk=settings.SITE_ID, defaults={"domain": "testserver", "name": "CD Spec Viewer"}
    )
    google, created = SocialApp.objects.get_or_create(
        provider="google", defaults={"name": "Google (tests)", "client_id": "test-client", "secret": "test-secret"}
    )
    google.sites.add(site)
    _make_account_type(STUDENT, STUDENT_PERMISSIONS)
    _make_account_type(ADMINISTRATOR, ADMINISTRATOR_PERMISSIONS)


def _make_account_type(name, permission_names):
    """Make the group that stands for an account type."""
    group, created = Group.objects.get_or_create(name=name)
    group.permissions.set(Permission.objects.filter(codename__in=permission_names))
    return group


def make_user(username, account_type=PUBLIC, password="correct horse battery"):
    """Make a user of one account type, with a confirmed email address, and
    return it. A Public account belongs to no group."""
    user = get_user_model().objects.create_user(
        username=username, email=username + "@example.com", password=password
    )
    EmailAddress.objects.create(user=user, email=user.email, verified=True, primary=True)
    set_account_type(user, account_type)
    return user


def set_account_type(user, account_type):
    """Give a user an account type, the way an administrator does: by
    choosing the user's group. An Administrator may also use the
    administration site, which is what "staff" means to Django."""
    user.groups.clear()
    if account_type != PUBLIC:
        user.groups.add(Group.objects.get(name=account_type))
    user.is_staff = account_type == ADMINISTRATOR
    user.is_superuser = account_type == ADMINISTRATOR
    user.save()


def sign_in(client, username, account_type=PUBLIC):
    """Make a user of this account type, sign the test client in as that
    user, and return the user."""
    user = make_user(username, account_type)
    client.force_login(user)
    return user


# ---------------------------------------------------------------------------
# Instrument files and runs
# ---------------------------------------------------------------------------

# Five points of a made-up spectrum: wavelength, CD signal, voltage, absorbance.
SAMPLE_POINTS = (
    (260.0, 1.25, 310.5, 0.91),
    (259.0, 1.5, 312.25, 0.93),
    (258.0, -0.75, 315.0, 0.96),
    (257.0, -2.5, 320.75, 1.02),
    (256.0, -4.125, 329.5, 1.11),
)


def instrument_text(points=SAMPLE_POINTS, y_units="CD [mdeg]", extra_lines=("Accumulations,1", "Temperature,20 C")):
    """The text of a file as the instrument exports it: header lines, the
    line XYDATA, one line for each point, then any extended data."""
    lines = [
        "TITLE,",
        "DATA TYPE,",
        "ORIGIN,JASCO",
        "DATE,20/03/09",
        "TIME,15:46:37",
        "XUNITS,NANOMETERS",
        "YUNITS," + y_units,
        "Y2UNITS,HT [V]",
        "Y3UNITS,ABSORBANCE",
        "FIRSTX,%s" % points[0][0],
        "LASTX,%s" % points[-1][0],
        "NPOINTS,%d" % len(points),
        "XYDATA",
    ]
    for point in points:
        lines.append(",".join(str(value) for value in point))
    lines.extend(extra_lines)
    return "\r\n".join(lines) + "\r\n"


def instrument_file(name="sample-run.csv", **options):
    """An instrument file ready to upload. The options are those of
    instrument_text."""
    return SimpleUploadedFile(name, instrument_text(**options).encode("utf-8"), content_type="text/csv")


def upload_form(**changes):
    """The upload form, filled in, with an instrument file attached. Pass a
    field by name to change it, or pass None to leave it out."""
    data = {
        "run_title": "Lysozyme, 20 C",
        "run_user": "Ada Lovelace",
        "run_description": "Stock lysozyme in phosphate buffer.",
        "source_file": instrument_file(),
        "protein_concentration": "0.5",
        "pathlength": "0.1",
        "number_of_amino_acids": "129",
    }
    data.update(changes)
    return {name: value for name, value in data.items() if value is not None}


def make_run(title, uploaded_by=None, students=False, public=False, points=SAMPLE_POINTS,
             y_units="CD [mdeg]", **fields):
    """Put a run straight into the database and return it.

    ``students`` and ``public`` are the two visibility choices of REQ-009.
    Any other SpecRun field can be given by name.
    """
    fields.setdefault("run_user", "Ada Lovelace")
    fields.setdefault("run_description", "About " + title)
    fields.setdefault("run_date", timezone.make_aware(datetime.datetime(2020, 3, 9, 15, 46, 37)))
    fields.setdefault("protein_concentration", "0.5")
    fields.setdefault("pathlength", "0.1")
    fields.setdefault("number_of_amino_acids", 129)
    return SpecRun.objects.create(
        run_title=title,
        upload_user=uploaded_by,
        upload_user_string=uploaded_by.username if uploaded_by else "",
        visible_student=students,
        visible_public=public,
        data=[list(point) for point in points],
        data_points=len(points),
        source_file=instrument_file(points=points, y_units=y_units),
        x_units="NANOMETERS",
        y_units=y_units,
        y2_units="HT [V]",
        y3_units="ABSORBANCE",
        **fields
    )


# The columns the index asks for, in the order its table has them.
INDEX_COLUMNS = ("pk", None, "run_title", "run_user", "upload_user_string", "upload_date", "data_points")


def index_rows(client, search="", order_by="upload_date", descending=True, uploaded_by=None):
    """The rows the index would show, as a list of dictionaries.

    The index page is an empty table that the browser fills by asking the
    site for rows. This asks the same question the browser does, so a test
    sees exactly what a user would.
    """
    address = "/cdspec/spec_run_data/"
    if uploaded_by is not None:
        address += uploaded_by + "/"
    question = {"draw": 1, "start": 0, "length": 100, "search[value]": search, "search[regex]": "false"}
    for position, column in enumerate(INDEX_COLUMNS):
        question["columns[%d][data]" % position] = column or ""
        question["columns[%d][name]" % position] = ""
        question["columns[%d][searchable]" % position] = "true" if column else "false"
        question["columns[%d][orderable]" % position] = "true" if column else "false"
        question["columns[%d][search][value]" % position] = ""
        question["columns[%d][search][regex]" % position] = "false"
    question["order[0][column]"] = INDEX_COLUMNS.index(order_by)
    question["order[0][dir]"] = "desc" if descending else "asc"
    return client.get(address, question).json()["data"]


def index_titles(client, **options):
    """The titles of the runs the index would show. The options are those of
    index_rows."""
    return [row["run_title"] for row in index_rows(client, **options)]


def nothing_to_test_yet(test_case, what):
    """Fail a test for a feature that has no page or form at all yet.

    A test needs something to call. Where the site has nothing for a
    criterion, the test says so and fails, and carries the "not yet built"
    mark. Whoever builds the feature replaces this call with a real test
    before writing the code.
    """
    test_case.fail("Nothing to test yet: " + what)


def page_text(response):
    """The page a response holds, as text."""
    return response.content.decode()


# ---------------------------------------------------------------------------
# Marks for tests that cannot simply pass or fail yet
# ---------------------------------------------------------------------------

def not_yet_built(test):
    """Mark a test for an acceptance criterion the site does not meet yet.

    The test still runs. While it fails it is reported as an "expected
    failure" and the run stays green. On the day somebody builds the
    feature, the test passes, the run reports an "unexpected success" and
    fails: that is the signal to delete this mark.

    To see why a marked test fails, run with SHOW_NOT_YET_BUILT=1, which
    switches the mark off.
    """
    if os.environ.get("SHOW_NOT_YET_BUILT"):
        return test
    return unittest.expectedFailure(test)


def manual(check):
    """Mark an acceptance criterion that a person has to check by hand.

    ``check`` is the number of the check in Tests/manual-checks.md, for
    example "M-017-3". The test is reported as skipped, with that number.
    """
    def mark(test):
        @functools.wraps(test)
        def skipped(self, *args, **kwargs):
            self.skipTest("Manual check %s: see Tests/manual-checks.md" % check)
        return skipped
    return mark


def in_browser(test_file):
    """Mark an acceptance criterion that is checked in a real browser.

    ``test_file`` is the name of the file in Tests/Browser that checks it,
    for example "test_browser_layout". The test here is reported as
    skipped, with that name, so that the requirement's own file still
    lists every criterion. Tests/readme.md says how to run the browser
    tests.
    """
    def mark(test):
        @functools.wraps(test)
        def skipped(self, *args, **kwargs):
            self.skipTest("Checked in a browser: see Tests/Browser/%s.py" % test_file)
        return skipped
    return mark


def open_question(question):
    """Mark an acceptance criterion that waits for the client's answer.

    Nobody can write a test for a question, so the test is reported as
    skipped until the specification says what is wanted.
    """
    def mark(test):
        @functools.wraps(test)
        def skipped(self, *args, **kwargs):
            self.skipTest("Open question for the client: " + question)
        return skipped
    return mark
