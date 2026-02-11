import hashlib
import time

from django.conf import settings
from django.contrib.auth import logout
from django.http import HttpResponseGone
from django.views import View


class PreverifiedRegistrationView(View):
    """
    A registration backend which accepts e-mail addresses which have been
    validated by icepirate and immediately creates a user.
    """
    SIG_VALIDITY = 31 * 24 * 3600

    def _make_email_sig(self, email, when=None):
        ts = '%x/' % (when or time.time())
        key = settings.ICEPIRATE['key']
        return ts + hashlib.sha1(
            '%s:%s%s:%s' % (key, ts, email, key)).hexdigest()

    def _email_sig_is_ok(self, email, email_sig):
        try:
            ts, sig = email_sig.split('/')
            ts = int(ts, 16)
            if time.time() - ts > self.SIG_VALIDITY:
                return False
            return email_sig == self._make_email_sig(email, when=ts)
        except (AttributeError, ValueError, IndexError, KeyError):
            return False

    def dispatch(self, request, *args, **kwargs):
        """Deprecated.

        This view depended on django-registration-redux. It should be re-implemented
        using django-allauth if the IcePirate pre-verified signup flow is still needed.
        """
        return HttpResponseGone('This endpoint has been deprecated.')
