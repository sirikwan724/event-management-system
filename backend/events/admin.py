from django.contrib import admin

# Register your models here.
# events/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Event, Registration, Bookmark

# ----- User -----
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    # ช่องที่โชว์ในตาราง
    list_display = (
        "email", "username", "first_name", "last_name",
        "department", "position", "is_staff", "is_superuser",
    )
    list_filter = ("is_staff", "is_superuser", "is_active", "department")
    search_fields = ("email", "username", "first_name", "last_name")
    ordering = ("email",)

    # กลุ่มฟิลด์ในหน้าแก้ไขผู้ใช้
    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "phone", "department", "position")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    # ฟิลด์ในหน้าเพิ่มผู้ใช้ใหม่ (ใช้กับ USERNAME_FIELD เป็น email)
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "first_name", "last_name",
                       "phone", "department", "position",
                       "password1", "password2"),
        }),
    )

# ----- Event -----
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "event_type", "start_datetime",
                    "max_participants", "current_participants", "organizer")
    list_filter = ("status", "event_type", "start_datetime")
    search_fields = ("title", "description", "location")
    autocomplete_fields = ("organizer",)
    date_hierarchy = "start_datetime"
    ordering = ("-created_at",)

# ----- Registration -----
@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("user", "event", "status", "created_at", "canceled_at")
    list_filter = ("status", "created_at")
    search_fields = ("user__email", "user__username", "event__title")
    autocomplete_fields = ("user", "event")

# ----- Bookmark -----
@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ("user", "event", "created_at")
    search_fields = ("user__email", "user__username", "event__title")
    autocomplete_fields = ("user", "event")
