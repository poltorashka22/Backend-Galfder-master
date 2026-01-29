import uuid

from django.conf import settings
from django.db import models

from galfder.lib.models import AuditMixin


class Chat(AuditMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='chats',
    )
    document = models.ForeignKey(
        'Document',
        on_delete=models.CASCADE,
        related_name='chats',
        null=True,
        blank=True,
    )
