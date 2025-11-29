from django.contrib import admin
from .models import Service, ProgramPillar, HomeSection, ContactMessage

@admin.register(HomeSection)
class HomeSectionAdmin(admin.ModelAdmin):
    list_display = ("title", "section_type", "order", "is_active", "updated_at")
    list_filter = ("section_type", "is_active")
    ordering = ("order",)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active", "updated_at")
    list_filter = ("is_active",)
    ordering = ("order",)
    search_fields = ("title", "short_description", "body")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(ProgramPillar)
class ProgramPillarAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active", "updated_at")
    list_filter = ("is_active",)
    ordering = ("order",)
    search_fields = ("title", "short_description", "body")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at")
    search_fields = ("name", "email", "message")
    ordering = ("-created_at",)
