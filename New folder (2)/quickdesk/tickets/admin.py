from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Ticket

# ✅ Custom User Admin
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        (None, {'fields': ('role',)}),
    )
    list_display = ('username', 'email', 'role', 'is_staff', 'is_superuser')
    list_filter = ('role', 'is_staff', 'is_superuser')

# ✅ Ticket Admin
class TicketAdmin(admin.ModelAdmin):
    list_display = ('subject', 'status', 'category', 'user', 'assigned_to', 'created_at')
    list_filter = ('status', 'category')
    search_fields = ('subject', 'description')

admin.site.register(User, UserAdmin)
admin.site.register(Ticket, TicketAdmin)
