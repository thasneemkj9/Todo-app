from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import Profile, Todo

User = get_user_model()


class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email']


class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'full_name', 'verified']
    list_editable = ['verified']


class TodoAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'completed', 'user', 'created_at']


# Register models here (OUTSIDE class)
admin.site.register(User, UserAdmin)
admin.site.register(Profile, ProfileAdmin)
admin.site.register(Todo, TodoAdmin)
