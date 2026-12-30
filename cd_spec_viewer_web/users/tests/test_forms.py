"""Unit tests for the users app's forms."""
from django.test import TestCase

from users.forms import UserCreationForm
from users.tests.helpers import TEST_PASSWORD, TEST_USERNAME


class UserCreationFormTests(TestCase):
    """The form that makes a new user refuses a username already in use."""

    def sign_up_form(self):
        """Return the form filled in with the test username and password."""
        return UserCreationForm({
            "username": TEST_USERNAME,
            "password1": TEST_PASSWORD,
            "password2": TEST_PASSWORD,
        })

    def test_new_username_is_accepted(self):
        form = self.sign_up_form()

        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.clean_username(), TEST_USERNAME)

    def test_username_already_taken_is_refused(self):
        # The first form makes the user, so the second asks for a taken name.
        self.sign_up_form().save()
        form = self.sign_up_form()

        self.assertFalse(form.is_valid())
        self.assertEqual(list(form.errors), ["username"])
