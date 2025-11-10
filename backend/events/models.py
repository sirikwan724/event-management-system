# events/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import EmailValidator
from django.core.exceptions import ValidationError
from django.conf import settings
from django.utils import timezone

def validate_ubu_email(email):
    if not email.endswith('@ubu.ac.th'):
        raise ValidationError('อีเมลต้องเป็น @ubu.ac.th เท่านั้น')

class User(AbstractUser):
    email = models.EmailField(
        unique=True,
        validators=[EmailValidator(), validate_ubu_email],
        help_text='อีเมลต้องเป็น @ubu.ac.th เท่านั้น'
    )
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)
    position = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

class Event(models.Model):
    EVENT_STATUS = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    EVENT_TYPE = [
        ('workshop', 'Workshop'),
        ('seminar', 'Seminar'),
        ('training', 'Training'),
        ('conference', 'Conference'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    event_type = models.CharField(max_length=20, choices=EVENT_TYPE, default='workshop')
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    location = models.CharField(max_length=200)
    max_participants = models.PositiveIntegerField(default=50)
    current_participants = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=EVENT_STATUS, default='draft')
    organizer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='organized_events')
    image = models.ImageField(upload_to='event_images/', null=True, blank=True)
    requirements = models.TextField(blank=True)
    contact_info = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def available_spots(self):
        remaining = self.max_participants - self.current_participants
        return remaining if remaining > 0 else 0

    @property
    def is_full(self):
        return self.current_participants >= self.max_participants

class RegistrationStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    CANCELLED = "cancelled", "Cancelled"

# ----- ตารางการลงทะเบียน -----
class Registration(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="registrations"
    )
    event = models.ForeignKey(
        "Event", on_delete=models.CASCADE, related_name="registrations"
    )
    status = models.CharField(
        max_length=16, choices=RegistrationStatus.choices, default=RegistrationStatus.ACTIVE
    )
    created_at = models.DateTimeField(auto_now_add=True)
    canceled_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "event"], name="uniq_user_event")
        ]
        indexes = [
            models.Index(fields=["user", "status"]),
            models.Index(fields=["event", "status"]),
        ]

    def cancel(self):
        if self.status == RegistrationStatus.ACTIVE:
            self.status = RegistrationStatus.CANCELLED
            self.canceled_at = timezone.now()
            self.save(update_fields=["status", "canceled_at"])

# ----- ตารางบันทึกกิจกรรมที่สนใจ -----
class Bookmark(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bookmarks"
    )
    event = models.ForeignKey(
        "Event", on_delete=models.CASCADE, related_name="bookmarks"
    )
    note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:  
        unique_together = ("user", "event")
        constraints = [
            models.UniqueConstraint(fields=["user", "event"], name="uniq_bookmark_user_event")
        ]
        indexes = [
            models.Index(fields=["user"]),
            models.Index(fields=["event"]),
        ]


