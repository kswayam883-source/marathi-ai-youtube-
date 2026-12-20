
import os
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-2.5-flash"


def generate_script():
    if not API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing in GitHub Secrets.")

    today = datetime.now(timezone.utc).strftime("%d-%m-%Y")

    prompt = f"""
You are an expert Marathi educational YouTube Shorts scriptwriter.

Today's date: {today}

Select one interesting educational topic from:
History, Geography, Science or General Knowledge.

Create a unique Marathi YouTube Shorts script.

Requirements:
- Duration: 45 to 60 seconds.
- Language: Simple, clear Marathi.
- Start with an attractive hook.
- Include accurate, verifiable facts.
- Avoid unsupported claims and fake information.
- End with an engaging question.
- Include visual suggestions for each scene.

Return in Marathi using this format:

विषय:
आकर्षक शीर्षक:
व्हॉइसओव्हर स्क्रिप्ट:
दृश्य सूचना:
स्क्रीनवरील मजकूर:
तथ्य पडताळणीसाठी संदर्भ:
"""

    url = (
        "https://generativelanguage.googleapis.com/v1beta/"
        f"models/{MODEL}:generateContent?key={API_KEY}"
    )

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1800
        }
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        script = result["candidates"][0]["content"]["parts"][0]["text"]

        os.makedirs("output", exist_ok=True)

        filename = datetime.now(timezone.utc).strftime(
            "output/script_%Y%m%d_%H%M%S.md"
        )

        with open(filename, "w", encoding="utf-8") as file:
            file.write(script)

        print("SUCCESS: Marathi script generated!")
        print(script)
        print("Saved:", filename)

    except urllib.error.HTTPError as error:
        print("Gemini API Error:", error.code)
        print(error.read().decode("utf-8"))
        raise

    except Exception as error:
        print("Automation Error:", str(error))
        raise


if __name__ == "__main__":
    generate_script()
