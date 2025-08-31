from django.contrib import admin
from .models import SocialAccount, OAuthToken, ScheduledPost

@admin.register(SocialAccount)
class SocialAccountAdmin(admin.ModelAdmin):
    list_display = ("user", "platform", "handle", "account_id", "created_at")
    search_fields = ("handle", "account_id")
    list_filter = ("platform",)

@admin.register(OAuthToken)
class OAuthTokenAdmin(admin.ModelAdmin):
    list_display = ("account", "expires_at", "updated_at")

@admin.register(ScheduledPost)
class ScheduledPostAdmin(admin.ModelAdmin):
    list_display = ("user", "platform", "account", "scheduled_for", "status", "external_post_id")
    list_filter = ("platform", "status")
    search_fields = ("text", "external_post_id")
