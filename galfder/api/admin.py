from django.contrib import admin
from django.db import models
from solo.admin import SingletonModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import TabularInline
from unfold.contrib.forms.widgets import WysiwygWidget

from .models.chat import Chat
from .models.document import Document
from .models.llm_config import LLMConfig
from .models.message import Message
from .models.template import Template


@admin.register(Template)
class TemplateAdmin(ModelAdmin):
    list_display = (
        'id',
        'name',
        'content',
        'created_at',
        'updated_at',
        'created_by',
    )


class MessagesInline(TabularInline):
    model = Message
    tab = True
    extra = 0


@admin.register(Chat)
class ChatAdmin(ModelAdmin):
    inlines = [MessagesInline]

    readonly_fields = ('id', 'created_by', 'created_at', 'updated_at')

    fields = ('name', 'user', 'document')

    list_display = (
        'id',
        'name',
        'user',
        'document',
        'created_at',
        'updated_at',
        'created_by',
    )


@admin.register(Document)
class DocumentAdmin(ModelAdmin):
    list_display = (
        'id',
        'name',
        'file',
        'created_at',
        'updated_at',
        'created_by',
    )


@admin.register(LLMConfig)
class LLMConfigAdmin(SingletonModelAdmin):
    formfield_overrides = {
        models.TextField: {
            'widget': WysiwygWidget,
        }
    }
