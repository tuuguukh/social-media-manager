from rest_framework import serializers
from .models import ScheduledPost, SocialAccount

class SocialAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialAccount
        fields = ["id", "platform", "handle", "account_id"]

class ScheduledPostSerializer(serializers.ModelSerializer):
    account = SocialAccountSerializer(read_only=True)
    account_id = serializers.PrimaryKeyRelatedField(
        queryset=SocialAccount.objects.all(), source="account", write_only=True
    )

    class Meta:
        model = ScheduledPost
        fields = ["id", "platform", "account", "account_id", "text", "media_url", "scheduled_for", "status"]
        read_only_fields = ["status"]

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)
