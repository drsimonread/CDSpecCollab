"""Unit tests for the users app's models."""
from django.test import TestCase

from users.tests.helpers import make_user


class UserModelTests(TestCase):
    """What a User can tell us about itself."""

    def test_absolute_url_is_the_users_detail_page(self):
        user = make_user()

        self.assertEqual(user.get_absolute_url(), "/users/" + user.username + "/")
