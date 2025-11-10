# backend/events/views.py
from django.core.exceptions import ValidationError
# from xml.dom import ValidationErr
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.db import transaction
from django.db.models import Exists, OuterRef, Value, BooleanField, F

from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from django.contrib.auth import login

from .models import User, Event, Registration, Bookmark, RegistrationStatus
from .serializers import (
    UserRegistrationSerializer, UserSerializer, LoginSerializer,
    EventSerializer, EventPublicSerializer,
    BookmarkSerializer, RegistrationSerializer
)

# Authentication

@api_view(['POST'])
@permission_classes([])
def register_user(request):
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'message': 'ลงทะเบียนสำเร็จ',
            'token': token.key,
            'user': UserSerializer(user).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([])
def login_user(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        token, _ = Token.objects.get_or_create(user=user)
        login(request, user)
        return Response({
            'message': 'เข้าสู่ระบบสำเร็จ',
            'token': token.key,
            'user': UserSerializer(user).data
        })
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    try:
        request.user.auth_token.delete()
        return Response({'message': 'ออกจากระบบสำเร็จ'})
    except Exception:
        return Response({'message': 'เกิดข้อผิดพลาด'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_profile(request):
    return Response(UserSerializer(request.user).data)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    serializer = UserSerializer(request.user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "อัปเดตโปรไฟล์สำเร็จ", "user": serializer.data})
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_account(request):
    request.user.delete()
    return Response({"message": "ลบบัญชีสำเร็จ"}, status=status.HTTP_204_NO_CONTENT)


# Events

class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Event.objects.filter(organizer=self.request.user).order_by("-created_at")
        # return Event.objects.filter(organizer=self.request.user)

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)


class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        
        return Event.objects.filter(organizer=self.request.user)

@api_view(["GET"])
@permission_classes([AllowAny])
def public_event_detail(request, event_id):
    """ดูรายละเอียดกิจกรรมแบบสาธารณะ"""
    qs = Event.objects.filter(
        pk=event_id,
        status="published",
        end_datetime__gt=timezone.now()
    )

    if request.user.is_authenticated:
        qs = qs.annotate(
            me_registered=Exists(
                Registration.objects.filter(
                    user=request.user, event=OuterRef("pk"), status=RegistrationStatus.ACTIVE
                )
            ),
            me_bookmarked=Exists(
                Bookmark.objects.filter(
                    user=request.user, event=OuterRef("pk")
                )
            ),
        )
    else:
        qs = qs.annotate(
            me_registered=Value(False, output_field=BooleanField()),
            me_bookmarked=Value(False, output_field=BooleanField()),
        )

    event = qs.first()
    if not event:
        return Response({"detail": "ไม่พบกิจกรรมหรือไม่ได้เปิดเผยแพร่"}, status=404)

    return Response(EventPublicSerializer(event, context={"request": request}).data)  
    # return Response(EventPublicSerializer(event).data)


@api_view(["GET"])
@permission_classes([AllowAny])
def public_events(request):
    qs = Event.objects.filter(
    status__in=["published", "cancelled", "completed"],
    end_datetime__gt=timezone.now()
    ).order_by("start_datetime")
    # qs = Event.objects.filter(
    #     status="published",
    #     end_datetime__gt=timezone.now()
    # ).order_by("start_datetime")

    if request.user.is_authenticated:
        qs = qs.annotate(
            me_registered=Exists(
                Registration.objects.filter(user=request.user, event=OuterRef("pk"), status=RegistrationStatus.ACTIVE)
            ),
            me_bookmarked=Exists(
                Bookmark.objects.filter(user=request.user, event=OuterRef("pk"))
            ),
        )
    else:
        qs = qs.annotate(
            me_registered=Value(False, output_field=BooleanField()),
            me_bookmarked=Value(False, output_field=BooleanField()),
        )
    
    ser = EventPublicSerializer(qs, many=True, context={"request": request})
    return Response(ser.data)
    # return Response(EventPublicSerializer(qs, many=True).data)


@api_view(["POST", "DELETE", "PATCH"])
@permission_classes([IsAuthenticated])
def bookmark_view(request, event_id):
    user = request.user
    event = get_object_or_404(Event, pk=event_id)

    if request.method == "POST":
        bookmark, created = Bookmark.objects.get_or_create(user=user, event=event)
        return Response(
            BookmarkSerializer(bookmark).data,
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )

    if request.method == "PATCH":
        # อัปเดตโน้ต (สร้างถ้ายังไม่มี)
        bookmark, _ = Bookmark.objects.get_or_create(user=user, event=event)
        # ใช้ serializer partial update จะได้ตรวจสอบฟิลด์ให้อัตโนมัติ
        ser = BookmarkSerializer(bookmark, data=request.data, partial=True)
        ser.is_valid(raise_exception=True)
        ser.save()
        return Response(ser.data, status=status.HTTP_200_OK)

    # DELETE
    bookmark = Bookmark.objects.filter(user=user, event=event).first()
    if not bookmark:
        return Response({"detail": "Bookmark not found"}, status=status.HTTP_404_NOT_FOUND)
    bookmark.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def my_bookmarks(request):
    bookmarks = Bookmark.objects.filter(user=request.user).select_related("event")
    return Response(BookmarkSerializer(bookmarks, many=True).data)


# Registration

@api_view(["POST", "DELETE"])
@permission_classes([IsAuthenticated])
@transaction.atomic
def registration_view(request, event_id):
    user = request.user

    if request.method == "POST":
        event = get_object_or_404(Event.objects.select_for_update(), pk=event_id, status="published")

        if event.start_datetime <= timezone.now():
            return Response({"detail": "กิจกรรมเริ่มไปแล้ว"}, status=status.HTTP_400_BAD_REQUEST)
        if event.current_participants >= event.max_participants:
            return Response({"detail": "ที่นั่งเต็มแล้ว"}, status=status.HTTP_400_BAD_REQUEST)

        reg, created = Registration.objects.get_or_create(
            user=user, event=event,
            defaults={"status": RegistrationStatus.ACTIVE}
        )

        if not created and reg.status == RegistrationStatus.ACTIVE:
            return Response({"detail": "คุณลงทะเบียนไว้แล้ว"}, status=status.HTTP_200_OK)

        reg.status = RegistrationStatus.ACTIVE
        reg.canceled_at = None
        reg.save(update_fields=["status", "canceled_at"])

        Event.objects.filter(pk=event.pk).update(
            current_participants=F("current_participants") + 1
        )
        return Response({"message": "ลงทะเบียนสำเร็จ"}, status=status.HTTP_201_CREATED)

    # DELETE
    reg = Registration.objects.filter(
        user=user, event_id=event_id, status=RegistrationStatus.ACTIVE
    ).select_for_update().first()

    if not reg:
        return Response({"detail": "ยังไม่ได้ลงทะเบียนกิจกรรมนี้"}, status=status.HTTP_404_NOT_FOUND)

    reg.status = RegistrationStatus.CANCELLED
    reg.canceled_at = timezone.now()
    reg.save(update_fields=["status", "canceled_at"])

    Event.objects.filter(pk=event_id, current_participants__gt=0).update(
        current_participants=F("current_participants") - 1
    )
    return Response({"message": "ยกเลิกการลงทะเบียนแล้ว"}, status=status.HTTP_200_OK)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def my_registrations(request):
    regs = Registration.objects.filter(
        user=request.user, status=RegistrationStatus.ACTIVE
    ).select_related("event").order_by("-created_at")

    return Response(RegistrationSerializer(regs, many=True).data)

from django.conf import settings
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests

@api_view(['POST'])
@permission_classes([])
def google_login(request):
    idtoken_from_client = request.data.get('id_token')
    if not idtoken_from_client:
        return Response({"detail": "id_token is required"}, status=status.HTTP_400_BAD_REQUEST)

    client_id = getattr(settings, "GOOGLE_CLIENT_ID", "")
    if not client_id:
        return Response({"detail": "Server missing GOOGLE_CLIENT_ID"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    try:
        idinfo = id_token.verify_oauth2_token(
            idtoken_from_client,
            google_requests.Request(),
            client_id,
            clock_skew_in_seconds=120,
        )

        iss = idinfo.get("iss")
        aud = idinfo.get("aud")
        if iss not in ("accounts.google.com", "https://accounts.google.com"):
            return Response({"detail": f"Invalid issuer: {iss}"}, status=400)
        if aud != client_id:
            return Response({"detail": f"Invalid audience: {aud}"}, status=400)

        email = (idinfo.get('email') or '').lower()
        email_verified = idinfo.get('email_verified', False)
        if not email_verified:
            return Response({"detail": "อีเมลยังไม่ยืนยันกับ Google"}, status=400)
        if not email.endswith('@ubu.ac.th'):
            return Response({"detail": "อนุญาตเฉพาะอีเมล @ubu.ac.th เท่านั้น"}, status=403)


        from django.utils.text import slugify
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            base_username = email.split('@')[0]
            base_username = slugify(base_username) or "user"
            candidate = base_username
            i = 0
            while User.objects.filter(username=candidate).exists():
                i += 1
                candidate = f"{base_username}-{i}"

            given_name = idinfo.get('given_name') or ''
            family_name = idinfo.get('family_name') or ''

            user = User(
                email=email,
                username=candidate,
                first_name=given_name,
                last_name=family_name,
                is_active=True
            )
            user.set_unusable_password()
            user.full_clean()
            user.save()

        token, _ = Token.objects.get_or_create(user=user)
        login(request, user)
        return Response({"message": "เข้าสู่ระบบด้วย Google สำเร็จ",
                         "token": token.key,
                         "user": UserSerializer(user).data}, status=200)

    except ValueError as e:
        return Response({"detail": f"verify failed: {e}"}, status=400)
    except ValidationError  as e:
        return Response({"detail": e.message_dict if hasattr(e, 'message_dict') else str(e)}, status=400)
    except Exception as e:
        return Response({"detail": f"server error: {e}"}, status=400)

