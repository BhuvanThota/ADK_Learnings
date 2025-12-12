import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure the API
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("Error: GOOGLE_API_KEY not found in .env file")
else:
    genai.configure(api_key=api_key)

    print("Checking available models for your API key...")
    print("-" * 30)
    
    try:
        # List all models
        for m in genai.list_models():
            # Only show models that support generating content (chatting)
            if 'generateContent' in m.supported_generation_methods:
                # remove "models/" prefix for cleaner output
                print(f"✅ {m.name.replace('models/', '')}")
    except Exception as e:
        print(f"Error checking models: {e}")


#          python check_models.py
# Checking available models for your API key...
# ------------------------------
# ✅ gemini-2.5-flash
# ✅ gemini-2.5-pro
# ✅ gemini-2.0-flash-exp
# ✅ gemini-2.0-flash
# ✅ gemini-2.0-flash-001
# ✅ gemini-2.0-flash-exp-image-generation
# ✅ gemini-2.0-flash-lite-001
# ✅ gemini-2.0-flash-lite
# ✅ gemini-2.0-flash-lite-preview-02-05
# ✅ gemini-2.0-flash-lite-preview
# ✅ gemini-exp-1206
# ✅ gemini-2.5-flash-preview-tts
# ✅ gemini-2.5-pro-preview-tts
# ✅ gemma-3-1b-it
# ✅ gemma-3-4b-it
# ✅ gemma-3-12b-it
# ✅ gemma-3-27b-it
# ✅ gemma-3n-e4b-it
# ✅ gemma-3n-e2b-it
# ✅ gemini-flash-latest
# ✅ gemini-flash-lite-latest
# ✅ gemini-pro-latest
# ✅ gemini-2.5-flash-lite
# ✅ gemini-2.5-flash-image-preview
# ✅ gemini-2.5-flash-image
# ✅ gemini-2.5-flash-preview-09-2025
# ✅ gemini-2.5-flash-lite-preview-09-2025
# ✅ gemini-3-pro-preview
# ✅ gemini-3-pro-image-preview
# ✅ nano-banana-pro-preview
# ✅ gemini-robotics-er-1.5-preview
# ✅ gemini-2.5-computer-use-preview-10-2025
# ✅ deep-research-pro-preview-12-2025