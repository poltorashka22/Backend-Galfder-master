from django.conf import settings
from haystack.components.generators.chat import OpenAIChatGenerator
from haystack.utils import Secret

generator = OpenAIChatGenerator(
    api_key=Secret.from_token(settings.LLM_API_KEY),
    model=settings.LLM_MODEL,
    api_base_url=settings.LLM_API_BASE_URL,
)
