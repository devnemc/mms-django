from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, UserType


@admin.register(UserType)
class UserTypeAdmin(admin.ModelAdmin):
    """
    Admin configuration for the UserType model.
    Enables display, search, and sorting in the Django admin panel.
    """
    list_display = ('id', 'name', 'created', 'updated')
    search_fields = ('name',)
    ordering = ('-created',)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Admin configuration for the custom User model.
    Extends Django’s default UserAdmin to handle custom fields and layout.
    """

    fieldsets = (
        (None, {
            'fields': ('username', 'password')
        }),

        (_('Personal Info'), {
            'fields': (
                'first_name', 'last_name', 'email', 'phone', 'profile',
                'gender', 'dob', 'location', 'office'
            )
        }),

        (_('Permissions'), {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),

        (_('Important Dates'), {
            'fields': ('last_login', 'date_joined')
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'username', 'password1', 'password2',
                'email', 'first_name', 'last_name'
            ),
        }),
    )

    list_display = (
        'id', 'username', 'email', 'first_name', 'last_name',
        'phone', 'gender', 'location', 'office', 'is_active', 'is_staff'
    )

    list_filter = (
        'is_active', 'is_staff', 'is_superuser', 'office', 'gender'
    )

    search_fields = (
        'username', 'email', 'first_name', 'last_name', 'phone'
    )

    ordering = ('-date_joined',)

    filter_horizontal = ('groups', 'user_permissions')
