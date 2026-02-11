# -*- coding: utf-8 -*-

from allauth.account.forms import SignupForm
from django import forms


class Wasa2ilSignupForm(SignupForm):
    """Custom allauth signup form to preserve legacy fields.

    Collects explicit email consent (email_wanted) at signup and stores it
    on the user's UserProfile.
    """

    email_wanted = forms.BooleanField(required=False, initial=False)

    def save(self, request):
        user = super().save(request)

        # Profile should exist due to core.signals.ensure_userprofile.
        try:
            profile = user.userprofile
            profile.email_wanted = bool(self.cleaned_data.get('email_wanted'))
            profile.save(update_fields=['email_wanted'])
        except Exception:
            # If for some reason the profile doesn't exist yet, don't block signup.
            pass

        return user
