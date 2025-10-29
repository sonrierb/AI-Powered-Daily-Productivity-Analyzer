import os
import json
from groq import Groq
from dotenv import load_dotenv
import time

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_productivity(text, retries=2):
    """
    Stronger LLM handling:
    ✅ Strict JSON enforced
    ✅ Auto retry in case of malformed response
    ✅ Fallback model if primary model fails
    """

    prompt = f"""
You are an AI productivity analyst. Return ONLY valid JSON.

Input text:
{text}

Your output JSON must follow EXACTLY this structure:

{{
  "summary": "3-5 line summary",
  "classification": "Highly Productive | Moderately Productive | Unproductive",
  "reasoning": "Why this classification was made",
  "score": 0-100
}}

Rules:
- NO markdown
- NO additional commentary
- Only valid JSON response
"""

    models = [
        "llama-3.3-70b-specdec",  # Primary best model
        "llama-3.1-8b-instant"   # Fallback model
    ]

    last_error = None

    for model in models:
        for attempt in range(retries + 1):
            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.3,
                    max_tokens=400,
                )

                raw_output = response.choices[0].message.content.strip()

                # 💡 Extract only JSON
                start = raw_output.find("{")
                end = raw_output.rfind("}") + 1
                json_str = raw_output[start:end]

                parsed = json.loads(json_str)

                # ✅ Ensure required fields exist
                parsed.setdefault("summary", "No summary")
                parsed.setdefault("classification", "Unknown")
                parsed.setdefault("reasoning", "No reasoning")
                parsed.setdefault("score", 0)

                return parsed

            except Exception as e:
                last_error = f"{type(e).__name__}: {str(e)}"
                time.sleep(0.5)  # brief delay then retry

        # ⚠ If primary fails → log and try fallback model
        print(f"⚠ Model {model} failed after retries: {last_error}")

    # ❌ If all attempts fail return safe response
    return {
        "summary": "Could not analyze",
        "classification": "Unknown",
        "reasoning": last_error,
        "score": 0
    }


