"""
LLM Package
Local LLaMA Reasoning Layer
"""

from llm.reasoning import LLMReasoning, get_llm
from llm.prompts import (
    get_property_recommendation_prompt,
    get_comparison_analysis_prompt,
    SYSTEM_PROMPT
)

__all__ = [
    'LLMReasoning',
    'get_llm',
    'get_property_recommendation_prompt',
    'get_comparison_analysis_prompt',
    'SYSTEM_PROMPT'
]
