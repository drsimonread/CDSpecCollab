"""Unit tests for the users app's views.

Each test builds a request by hand with RequestFactory and gives it to the
view directly, so only the view's own code is tested: no middleware runs and
no template is drawn.
"""
from django.conf import settings
from django.contrib.auth.models import AnonymousUser
from django.http import Http404
from django.shortcuts import resolve_url
from django.test import RequestFactory, TestCase

from users.tests.helpers import make_user
from users.views import UserRedirectView, UserUpdateView, user_detail_view


class UserViewTestCase(TestCase):
    """What every test of a users view starts with: a user and a request."""

    def setUp(self):
        self.user = make_user()
        self.request = RequestFactory().get("/fake-url/")
        self.request.user = self.user


class UserUpdateViewTests(UserViewTestCase):
    """The page where a signed-in user changes their own details."""

    def setUp(self):
        super().setUp()
        self.view = UserUpdateView()
        self.view.request = self.request

    def test_success_address_is_the_users_detail_page(self):
        self.assertEqual(self.view.get_success_url(), "/users/" + self.user.username + "/")

    def test_object_edited_is_the_signed_in_user(self):
        self.assertEqual(self.view.get_object(), self.user)


class UserRedirectViewTests(UserViewTestCase):
    """The address that sends a signed-in user to their own page."""

    def test_redirects_to_the_users_detail_page(self):
        view = UserRedirectView()
        view.request = self.request

        self.assertEqual(view.get_redirect_url(), "/users/" + self.user.username + "/")


class UserDetailViewTests(UserViewTestCase):
    """A user's page: shown to anyone signed in, and to nobody else."""

    def test_signed_in_visitor_sees_the_page(self):
        self.request.user = make_user("grace")

        response = user_detail_view(self.request, username=self.user.username)

        self.assertEqual(response.status_code, 200)

    def test_visitor_not_signed_in_is_sent_to_sign_in(self):
        self.request.user = AnonymousUser()

        response = user_detail_view(self.request, username=self.user.username)

        self.assertEqual(response.status_code, 302)
        # LOGIN_URL in the settings is the name of the sign-in page, so it is
        # turned into that page's address before the two are compared.
        self.assertEqual(response.url, resolve_url(settings.LOGIN_URL) + "?next=/fake-url/")

    def test_unknown_username_is_not_found(self):
        with self.assertRaises(Http404):
            user_detail_view(self.request, username="nobody-of-this-name")
