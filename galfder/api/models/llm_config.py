from django.db import models
from solo.models import SingletonModel


class LLMConfig(SingletonModel):
    system_prompt_chat = models.TextField(null=False, blank=True, default='')

    system_prompt_comparison = models.TextField(null=False, blank=True, default='')
