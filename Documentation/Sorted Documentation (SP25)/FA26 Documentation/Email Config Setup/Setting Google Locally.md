Google sign-in can be configured locally without creating a Social Application
in Django admin. Set GOOGLE_OAUTH_CLIENT_ID and GOOGLE_OAUTH_CLIENT_SECRET in
the environment of the shell that starts the dev server. 

Obtain credentials securely; don't commit. 

Alternatively, create your own account (seperate from any personal email)
to test.

In Google Cloud, register this authorized redirect URI for local development:

http://127.0.0.1:8000/accounts/google/login/callback/

From the cd_spec_viewer_web directory, set the variables in the same shell
that starts the server:

export GOOGLE_OAUTH_CLIENT_ID="your-client-id"
export GOOGLE_OAUTH_CLIENT_SECRET="your-client-secret"

For Gmail SMTP, set the sender account and its Google App Password in the
environment that starts Django. App Passwords require 2-Step Verification;
do not use your regular Google password or commit the App Password:

export EMAIL_HOST_USER="your-sender@gmail.com"
export EMAIL_HOST_PASSWORD="your-google-app-password"
export DEFAULT_FROM_EMAIL="CD Spec Viewer Web <your-sender@gmail.com>"

The default email backend sends through Gmail SMTP. For local testing without
sending mail, set EMAIL_BACKEND to
django.core.mail.backends.console.EmailBackend. Verification messages and
links will be printed in the Django server terminal instead.

Do not also configure a Google Social Application in the database when using
the environment-based credentials, or Allauth may find duplicate Google app configurations.

Google sign-in is configured to let a verified Google email authenticate an
existing local account with the same email, then automatically link that
Google account. This is appropriate only while Google is a trusted identity
provider.

This includes the creation of a special gmail account that will be used 
for setting up Sign In with Google settings and sending confirmation and
error email configuration