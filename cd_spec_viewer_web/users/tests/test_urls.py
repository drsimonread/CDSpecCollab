"""Unit tests for the users app's addresses: each name gives its address, and
each address leads back to the view with that name."""
from django.test import TestCase
from django.urls import resolve, reverse

from users.tests.helpers import make_user


class UserUrlTests(TestCase):

    def test_detail_address(self):
        user = make_user()
        address = "/users/" + user.username + "/"

        self.assertEqual(reverse("users:detail", kwargs={"username": user.username}), address)
        self.assertEqual(resolve(address).view_name, "users:detail")

    def test_update_address(self):
        self.assertEqual(reverse("users:update"), "/users/~update/")
        self.assertEqual(resolve("/users/~update/").view_name, "users:update")

    def test_redirect_address(self):
        self.assertEqual(reverse("users:redirect"), "/users/~redirect/")
        self.assertEqual(resolve("/users/~redirect/").view_name, "users:redirect")
