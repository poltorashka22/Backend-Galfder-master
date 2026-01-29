import uuid

from django.db import models

from galfder.lib.models import AuditMixin


class Template(AuditMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    content = models.FileField(upload_to='templates')
