from __future__ import annotations

import uuid

from django.db import models

from galfder.api.models.chat import Chat
from galfder.lib.models import AuditMixin


class Role(models.TextChoices):
    USER = 'user'
    ASSISTANT = 'assistant'


class Message(AuditMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.CharField(max_length=255, choices=Role.choices)
    content = models.TextField()

    chat = models.ForeignKey(
        'Chat',
        on_delete=models.CASCADE,
        related_name='messages',
    )

    @classmethod
    async def export(cls, chat: Chat) -> list[Message]:
        return list(m async for m in chat.messages.order_by('-created_at'))
