"""
LLM Reasoning Engine
Integrates local LLaMA for decision intelligence
"""

import logging
from typing import Dict, List, Any, Optional
import ollama
import config
from llm.prompts import (
    get_property_recommendation_prompt,
    get_comparison_analysis_prompt,
    SYSTEM_PROMPT
)

logger = logging.getLogger(__name__)


class LLMReasoning:
    """
    Local LLaMA reasoning engine
    Handles all AI decision-making and explanation generation
    """
    
    def __init__(
        self,
        model: str = config.OLLAMA_MODEL,
        temperature: float = config.LLM_TEMPERATURE
    ):
        self.model = model
        self.temperature = temperature
        
        # Test connection to Ollama
        try:
            ollama.list()
            logger.info(f"Connected to Ollama. Using model: {self.model}")
        except Exception as e:
            logger.error(f"Failed to connect to Ollama: {e}")
            logger.error("Make sure Ollama is running: ollama serve")
    
    def generate_response(
        self,
        prompt: str,
        system_prompt: str = SYSTEM_PROMPT,
        max_tokens: int = config.LLM_MAX_TOKENS
    ) -> str:
        """
        Generate LLM response with error handling
        
        Args:
            prompt: User/task prompt
            system_prompt: System instructions
            max_tokens: Maximum response length
            
        Returns:
            Generated text response
        """
        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': prompt}
                ],
                options={
                    'temperature': self.temperature,
                    'num_predict': max_tokens
                }
            )
            
            return response['message']['content']
            
        except Exception as e:
            logger.error(f"LLM generation error: {e}")
            return self._get_fallback_response()
    
    def _get_fallback_response(self) -> str:
        """Fallback response when LLM fails"""
        return """Unable to generate AI analysis. Please ensure:
1. Ollama is running (ollama serve)
2. Model is pulled (ollama pull llama3.1)
3. Check logs for specific errors"""
    
    # ========================================
    # HIGH-LEVEL REASONING FUNCTIONS
    # ========================================
    
    def recommend_property(
        self,
        scored_properties: List[Dict],
        user_preferences: Dict[str, Any],
        mode: str = 'tenant'
    ) -> str:
        """
        Generate property recommendation with reasoning
        
        Args:
            scored_properties: Properties with scores
            user_preferences: User's stated preferences
            mode: 'tenant' or 'investor'
            
        Returns:
            Recommendation text with explanation
        """
        
        if not scored_properties:
            return "No properties found matching your criteria. Try adjusting your filters."
        
        # Generate prompt
        prompt = get_property_recommendation_prompt(
            scored_properties,
            user_preferences,
            mode
        )
        
        # Get LLM reasoning
        recommendation = self.generate_response(prompt)
        
        logger.info(f"Generated recommendation for {len(scored_properties)} properties in {mode} mode")
        
        return recommendation
    
    def compare_properties_analysis(
        self,
        properties: List[Dict],
        mode: str = 'tenant'
    ) -> str:
        """
        Generate comparative analysis of multiple properties
        
        Args:
            properties: List of properties to compare
            mode: 'tenant' or 'investor'
            
        Returns:
            Comparison analysis text
        """
        
        if len(properties) < 2:
            return "Need at least 2 properties to compare."
        
        # Generate prompt
        prompt = get_comparison_analysis_prompt(properties, mode)
        
        # Get LLM analysis
        analysis = self.generate_response(prompt)
        
        logger.info(f"Generated comparison for {len(properties)} properties")
        
        return analysis
    
    def explain_scores(
        self,
        property_data: Dict,
        mode: str = 'tenant'
    ) -> str:
        """
        Explain why a property received certain scores
        
        Args:
            property_data: Property with score data
            mode: 'tenant' or 'investor'
            
        Returns:
            Explanation text
        """
        
        scores = {
            'budget_fit_score': property_data.get('budget_fit_score', 0),
            'lifestyle_score': property_data.get('lifestyle_score', 0),
            'location_score': property_data.get('location_score', 0),
            'final_score': property_data.get('final_score', 0)
        }
        
        explanation = property_data.get('explanation', '')
        
        # If we already have a good explanation, enhance it with LLM
        prompt = f"""Enhance this property scoring explanation for a {mode}:

Property: {property_data['locality']}, {property_data['city']}
Price: ₹{property_data['price']/100000:.1f}L
Current Explanation: {explanation}

Scores:
- Budget Fit: {scores['budget_fit_score']}
- Lifestyle: {scores['lifestyle_score']}
- Location: {scores['location_score']}
- Overall: {scores['final_score']}

Provide 2-3 sentences that add context or insight beyond the basic explanation.
"""
        
        enhanced = self.generate_response(prompt)
        
        return enhanced
    
    def generate_decision_summary(
        self,
        best_property: Dict,
        alternatives: List[Dict],
        user_preferences: Dict[str, Any],
        mode: str = 'tenant'
    ) -> str:
        """
        Generate final decision summary and recommendation
        
        Args:
            best_property: Top recommended property
            alternatives: Other good options
            user_preferences: User's preferences
            mode: 'tenant' or 'investor'
            
        Returns:
            Decision summary text
        """
        
        budget = user_preferences.get('budget', 100)
        
        prompt = f"""Provide a final decision summary for a {mode} with ₹{budget}L budget.

TOP RECOMMENDATION:
- {best_property['locality']}, {best_property['city']}
- ₹{best_property['price']/100000:.1f}L, {best_property['bedrooms']}BHK
- Score: {best_property.get('final_score', 0)}/1.0

ALTERNATIVES CONSIDERED: {len(alternatives)} other properties

In 3-4 sentences:
1. Confirm the top recommendation
2. State the key reason it's the best choice
3. Mention what to do next (schedule visit, negotiate, etc.)
4. Optional: One consideration to keep in mind

Be encouraging but realistic.
"""
        
        summary = self.generate_response(prompt)
        
        return summary


# Global LLM instance
_llm_instance = None


def get_llm() -> LLMReasoning:
    """Get or create global LLM reasoning instance"""
    global _llm_instance
    
    if _llm_instance is None:
        _llm_instance = LLMReasoning()
    
    return _llm_instance


if __name__ == "__main__":
    # Test LLM connection
    llm = get_llm()
    
    print("\n" + "="*60)
    print("🧠 LLM REASONING ENGINE TEST")
    print("="*60)
    
    test_response = llm.generate_response(
        "Explain in one sentence why location matters for real estate investment."
    )
    
    print(f"\n✅ LLM Response:\n{test_response}")
    print("\n" + "="*60 + "\n")
