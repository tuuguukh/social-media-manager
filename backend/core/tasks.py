import logging
from celery import shared_task
from django.utils import timezone
from .models import ScheduledPost

log = logging.getLogger(__name__)

@shared_task
def publish_due_posts():
    now = timezone.now()
    qs = ScheduledPost.objects.filter(status=ScheduledPost.Status.SCHEDULED, scheduled_for__lte=now)
    count = 0
    for post in qs.select_related("account", "account__token"):
        try:
            # TODO: Integrate real platform APIs (Facebook/Instagram etc.).
            # For now, simulate success.
            post.status = ScheduledPost.Status.POSTED
            post.external_post_id = f"sim-{post.id}"
            post.error_message = None
            post.save(update_fields=["status", "external_post_id", "error_message", "updated_at"])
            count += 1
        except Exception as e:
            post.status = ScheduledPost.Status.FAILED
            post.error_message = str(e)
            post.save(update_fields=["status", "error_message", "updated_at"])
            log.exception("Failed to publish post %s", post.id)
    return count
