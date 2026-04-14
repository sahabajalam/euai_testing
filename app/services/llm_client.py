"""LLM client helpers.

DESIGNED TO TRIGGER:
  - AI-002 (llm_usage): imports both the `openai` and `anthropic` SDKs
    plus `langchain`, stacking signal for the generative-AI transparency rule.
"""

import os

import openai
import anthropic
import langchain  # noqa: F401 — imported for signal only
from langchain_core.messages import HumanMessage  # noqa: F401


def get_openai_client() -> openai.OpenAI:
    return openai.OpenAI(api_key=os.environ["OPENAI_API_KEY"])


def get_anthropic_client() -> anthropic.Anthropic:
    return anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
