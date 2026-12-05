from django.contrib import admin

# Register your models here.
from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("created_at", "name", "email", "subject", "emailed")
    list_filter = ("emailed",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at",)
