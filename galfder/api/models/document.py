import uuid

from django.db import models

from galfder.lib.models import AuditMixin


class Document(AuditMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to='documents')
