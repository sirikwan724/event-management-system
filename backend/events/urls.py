# backend/events/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path("auth/register/", views.register_user, name="register_user"),
    path("auth/login/", views.login_user, name="login_user"),
    path("auth/logout/", views.logout_user, name="logout_user"),
    path("auth/profile/", views.get_profile, name="get_profile"),
    path("auth/profile/update/", views.update_profile, name="update_profile"),
    path("auth/delete/", views.delete_account, name="delete_account"),

    # Events
    path("events/", views.EventListCreateView.as_view(), name="event_list_create"),
    path("events/<int:pk>/", views.EventDetailView.as_view(), name="event_detail"),
    path("events/public/", views.public_events, name="public_events"),
    # เพิ่มบรรทัดนี้ใน urlpatterns
    path("events/<int:event_id>/public/", views.public_event_detail, name="public_event_detail"),

    # Bookmarks
    path("events/<int:event_id>/bookmark/", views.bookmark_view, name="bookmark_event"),
    path("me/bookmarks/", views.my_bookmarks, name="my_bookmarks"),

    # Registrations
    path("events/<int:event_id>/register/", views.registration_view, name="register_event"),
    path("me/registrations/", views.my_registrations, name="my_registrations"),

    path('auth/google/', views.google_login, name='google_login'),

]
