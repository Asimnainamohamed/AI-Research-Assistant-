import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def summarize_text(text, topic="Research Topic"):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Error: GROQ_API_KEY not found. Please check your .env file."

    client = Groq(api_key=api_key)

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional research assistant. Generate a structured report with these sections: Executive Summary, Key Findings, Detailed Analysis, Current Trends, Conclusion."
                },
                {
                    "role": "user",
                    "content": f"Write a detailed research report about '{topic}' based on this content:\n\n{text[:4000]}"
                }
            ],
            temperature=0.7,
            max_tokens=2000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"