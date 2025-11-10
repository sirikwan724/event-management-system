# serializers.py
from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, Event, Bookmark, Registration, RegistrationStatus

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['email', 'username', 'first_name', 'last_name', 'phone', 
                 'department', 'position', 'password', 'password_confirm']

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("รหัสผ่านไม่ตรงกัน")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 
                 'phone', 'department', 'position', 'created_at']
        read_only_fields = ['id', 'created_at']

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        if email and password:
            user = authenticate(username=email, password=password)
            if not user:
                raise serializers.ValidationError('อีเมลหรือรหัสผ่านไม่ถูกต้อง')
            if not user.is_active:
                raise serializers.ValidationError('บัญชีถูกระงับ')
            attrs['user'] = user
            return attrs
        else:
            raise serializers.ValidationError('กรุณากรอกอีเมลและรหัสผ่าน')


class EventSerializer(serializers.ModelSerializer):
    organizer_name = serializers.CharField(source='organizer.get_full_name', read_only=True)
    organizer_email = serializers.CharField(source='organizer.email', read_only=True)
    available_spots = serializers.ReadOnlyField()
    is_full = serializers.ReadOnlyField()

    class Meta:
        model = Event
        fields = [
            'id', 'title', 'description', 'event_type', 'start_datetime', 
            'end_datetime', 'location', 'max_participants', 'current_participants',
            'available_spots', 'is_full', 'status', 'organizer', 'organizer_name',
            'organizer_email', 'image', 'requirements', 'contact_info', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'organizer', 'current_participants', 'created_at', 'updated_at']

    def validate(self, attrs):
        if attrs['start_datetime'] >= attrs['end_datetime']:
            raise serializers.ValidationError("วันเวลาเริ่มต้องมาก่อนวันเวลาสิ้นสุด")
        
        if attrs['max_participants'] <= 0:
            raise serializers.ValidationError("จำนวนผู้เข้าร่วมสูงสุดต้องมากกว่า 0")
        
        return attrs
    
# class BookmarkSerializer(serializers.ModelSerializer):
#     event_title = serializers.CharField(source="event.title", read_only=True)
#     event_start = serializers.DateTimeField(source="event.start_datetime", read_only=True)
#     event = EventPublicSerializer(read_only=True)
#     # event = EventPublicSerializer(),
#     class Meta:
#         model = Bookmark
#         fields = ["id", "event", "note", "event_title", "event_start", "created_at"]
#         read_only_fields = ["id", "created_at", "event_title", "event_start"]
#         def get_event(self, obj):
#             e = obj.event
#             return {
#             "id": e.id, "title": e.title,
#             "start_datetime": e.start_datetime, "end_datetime": e.end_datetime,
#             "location": e.location,
#         }

# class EventPublicSerializer(serializers.ModelSerializer):
#     organizer_name = serializers.CharField(source='organizer.get_full_name', read_only=True)
#     organizer_email = serializers.CharField(source='organizer.email', read_only=True)
#     available_spots = serializers.ReadOnlyField()
#     is_full = serializers.ReadOnlyField()
#     me_registered = serializers.BooleanField(read_only=True)
#     me_bookmarked = serializers.BooleanField(read_only=True)

#     class Meta:
#         model = Event
#         fields = [
#             "id","title","event_type","start_datetime","end_datetime","location",
#             "max_participants","available_spots","is_full","status",
#             "me_registered","me_bookmarked",
#         ]

class EventPublicSerializer(serializers.ModelSerializer):
    organizer_name = serializers.CharField(source='organizer.get_full_name', read_only=True)
    organizer_email = serializers.CharField(source='organizer.email', read_only=True)

    # คำนวณใน serializer ปลอดภัยกว่า
    available_spots = serializers.SerializerMethodField()
    is_full = serializers.SerializerMethodField()

    # มาจาก annotate ใน view (หรือ default False)
    me_registered = serializers.BooleanField(read_only=True)
    me_bookmarked = serializers.BooleanField(read_only=True)

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "event_type",
            "start_datetime",
            "end_datetime",
            "location",
            "max_participants",
            "current_participants",   # ใส่ไว้ด้วยถ้าหน้า UI ใช้
            "available_spots",
            "is_full",
            "status",
            "organizer_name",
            "organizer_email",
            "me_registered",
            "me_bookmarked",
            # ถ้าหน้า detail ใช้รูป/รายละเอียด ให้ใส่เพิ่ม:
            "image",
            "description",
            "requirements",
            "contact_info",
            "created_at",
            "updated_at",
        ]

    def get_image(self, obj):
        if not getattr(obj, "image", None):
            return None
        request = self.context.get("request")
        url = obj.image.url
        return request.build_absolute_uri(url) if request else url

    def get_available_spots(self, obj):
        if obj.max_participants is None or obj.current_participants is None:
            return None
        try:
            return max(int(obj.max_participants) - int(obj.current_participants), 0)
        except Exception:
            return None

    def get_is_full(self, obj):
        if obj.max_participants is None or obj.current_participants is None:
            return False
        try:
            return int(obj.current_participants) >= int(obj.max_participants)
        except Exception:
            return False

class BookmarkSerializer(serializers.ModelSerializer):
    event_title = serializers.CharField(source="event.title", read_only=True)
    event_start = serializers.DateTimeField(source="event.start_datetime", read_only=True)
    event = EventPublicSerializer(read_only=True)
    class Meta:
        model = Bookmark
        fields = ["id", "event", "note", "event_title", "event_start", "created_at"]
        read_only_fields = ["id", "created_at", "event_title", "event_start"]
        def get_event(self, obj):
            e = obj.event
            return {
            "id": e.id, "title": e.title,
            "start_datetime": e.start_datetime, "end_datetime": e.end_datetime,
            "location": e.location,
        }

class RegistrationSerializer(serializers.ModelSerializer):
    event = serializers.SerializerMethodField()
    status = serializers.CharField(read_only=True)

    class Meta:
        model = Registration
        fields = ["id","status","created_at","canceled_at","event"]

    def get_event(self, obj):
        e = obj.event
        return {
            "id": e.id, "title": e.title,
            "start_datetime": e.start_datetime, "end_datetime": e.end_datetime
        }