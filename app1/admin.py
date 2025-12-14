from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from app1.models import Role, User, Ticket

# Register your models here.
admin.site.register(Role)
admin.site.register(Ticket)


@admin.register(User)
class UserAdmin(UserAdmin):
    model = User

    ordering = ('email',)
    list_display = ( 'email', 'username',  'role', 'is_active', 'is_staff')
    search_fields = ('email', 'username')

    fieldsets = UserAdmin.fieldsets + (
    ("Role Info", {"fields": ("role",)}),
    )
    add_fieldsets = (
    (None, {
        "classes": ("wide",),
        "fields": ("email", "username", "password1", "password2", "role",)
    }),
    )