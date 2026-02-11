from django.contrib.auth.models import User
from django.contrib.auth.signals import user_logged_in
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.dispatch import Signal

from allauth.account.signals import email_confirmed, user_signed_up

from core.models import UserProfile

from languagecontrol.utils import set_language


user_verified = Signal()


@receiver(post_save, sender=User)
def ensure_userprofile(sender, instance, **kwargs):
    '''
    Make sure that a user profile always exists per user.
    '''
    UserProfile.objects.get_or_create(user_id=instance.id)


@receiver(user_logged_in)
def set_language_on_login(sender, user, request, **kwargs):
    set_language(request, user.userprofile.language)


@receiver(user_signed_up)
def deactivate_on_signup(sender, request, user, **kwargs):
    """Match legacy behaviour: new users must confirm email before being active."""
    if user.is_active:
        user.is_active = False
        user.save(update_fields=['is_active'])


@receiver(email_confirmed)
def activate_on_email_confirmed(sender, request, email_address, **kwargs):
    """Activate the user once their email is confirmed."""
    user = email_address.user
    if not user.is_active:
        user.is_active = True
        user.save(update_fields=['is_active'])
