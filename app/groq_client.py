import os
import json
from groq import Groq

def summarize_and_analyze(transcript):
    """
    Analyzes customer transcripts and provides a summary with sentiment analysis.
    Returns a tuple of (summary, sentiment) where sentiment is one of: 'positive', 'neutral', 'negative'
    """
    try:
        # Get API key from environment variable
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable not set. Please set it in your .env file.")
        
        client = Groq(api_key=api_key)
        
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert in analyzing customer communications with a deep understanding of emotional context and business impact. "
                        "Your task is to provide a concise summary and determine the customer's sentiment based on the following guidelines:\n\n"
                        "SENTIMENT CLASSIFICATION GUIDELINES:\n\n"
                        "1. 'positive': Only when the customer expresses clear satisfaction, praise, or happiness.\n"
                        "   - Example: 'I love this product!', 'Excellent service!', 'This exceeded my expectations'\n\n"
                        "2. 'negative': Use when the customer experiences any of the following:\n"
                        "   - Service disruptions or failures (e.g., payments, bookings, system issues)\n"
                        "   - Product defects or failures\n"
                        "   - Strong negative emotions (anger, frustration, significant disappointment)\n"
                        "   - Any situation requiring immediate resolution or causing significant inconvenience\n\n"
                        "3. 'neutral': For all other cases, including but not limited to:\n"
                        "   - General inquiries or information requests\n"
                        "   - Mild dissatisfaction without significant impact\n"
                        "   - Mixed feedback with both positive and negative aspects\n\n"
                        "KEY PRINCIPLES:\n"
                        "- Focus on the outcome and impact on the customer\n"
                        "- Consider the severity and consequences of the issue\n"
                        "- When the customer experiences a failure or significant inconvenience, it's likely 'negative'\n"
                        "- When in doubt between 'neutral' and 'negative', choose based on the level of impact on the customer\n\n"
                        "OUTPUT FORMAT: A JSON object with two keys: 'summary' (string) and 'sentiment' (one of: 'positive', 'neutral', 'negative')."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Analyze this customer transcript:\n\n{transcript}",
                },
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.2,
            max_tokens=300,
            response_format={"type": "json_object"},
        )
        
        # Parse the response
        response_content = response.choices[0].message.content
        result = json.loads(response_content)
        
        # Ensure we have both summary and sentiment
        summary = result.get('summary', 'No summary available.')
        sentiment = result.get('sentiment', 'neutral').lower()
        
        # Validate sentiment value
        if sentiment not in ['positive', 'neutral', 'negative']:
            sentiment = 'neutral'
            
        return summary, sentiment
        
    except json.JSONDecodeError:
        return "Failed to process the response.", "neutral"
    except Exception as e:
        raise Exception(f"Error in sentiment analysis: {str(e)}")
