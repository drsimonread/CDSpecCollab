"""Things the users app's unit tests share."""
from django.contrib.auth import get_user_model

# Made-up sign-in details for the tests. No real account uses them.
TEST_USERNAME = "ada"
TEST_PASSWORD = "a-long-test-passphrase-42"


def make_user(username=TEST_USERNAME):
    """Make and save a user for a test to work with."""
    return get_user_model().objects.create_user(username=username, password=TEST_PASSWORD)
