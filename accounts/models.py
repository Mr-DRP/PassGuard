from django.contrib.auth.models import AbstractUser
from django.db import models
import pyotp


class CustomUser(AbstractUser):
    ROLE_CHOICES = [("user", "User"), ("admin", "Admin")]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="user")
    otp_secret = models.CharField(max_length=32, blank=True)
    is_2fa_verified = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.otp_secret:
            self.otp_secret = pyotp.random_base32()
        super().save(*args, **kwargs)

    def get_totp_uri(self):
        return pyotp.totp.TOTP(self.otp_secret).provisioning_uri(
            name=self.username,
            issuer_name="PassGuard",
        )

    def verify_otp(self, token):
        totp = pyotp.TOTP(self.otp_secret)
        return totp.verify(token)
