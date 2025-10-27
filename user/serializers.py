from django.contrib.auth.models import Permission
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from user.models import User


class ChangePasswordSerializer(serializers.Serializer):
    """
    Serializer for handling user password change.

    Fields:
    - old_password: the current password for validation
    - new_password: the new password to set, with validation rules applied

    Usage:
    Typically used in views where a user updates their password.
    """
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, validators=[validate_password])


class UserProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for displaying and updating user profile data.

    Includes:
    - All core user fields like first name, last name, phone, email, etc.
    - Write-only password field for optional updates
    - Computed fields for user's groups and permissions (direct only)

    This serializer is commonly used in profile detail or update endpoints.
    """
    password = serializers.CharField(write_only=True, required=False, min_length=6)
    role = serializers.SerializerMethodField()
    user_office = serializers.SerializerMethodField()
    user_title = serializers.SerializerMethodField()
    permissions = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = (
            'id', 'first_name', 'last_name', 'phone', 'email', 'office', 'username', 'location', 'gender', 'dob',
            'password', 'profile', 'user_office', 'user_title', 'role', 'permissions'
        )

        extra_kwargs = {
            'password': {'write_only': True, 'required': False},
            'profile': {'required': False, 'allow_null': True},
            'first_name': {'required': False, 'allow_blank': True},
            'last_name': {'required': False, 'allow_blank': True},
            'phone': {'required': False, 'allow_blank': True},
        }

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User(**validated_data)
        if password:
            user.set_password(password)
        user.save()
        return user

    def get_role(self, obj):
        return list(obj.groups.values_list('name', flat=True))

    def get_user_office(self, obj):
        return obj.office.name if obj.office else ""

    def get_user_title(self, obj):
        return obj.title.name if obj.title else ""

    def get_permissions(self, obj):
        user_perms = set(obj.user_permissions.values_list('codename', flat=True))
        group_perms = set(Permission.objects.filter(group__user=obj).values_list('codename', flat=True))
        return list(user_perms.union(group_perms))
