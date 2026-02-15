import os
import google.generativeai as genai

# Configure your key
os.environ["GOOGLE_API_KEY"] = "AIzaSyBOX41SIIOqgKmLaG_Xc0Bl_c2TfGeDc8Y"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

print("Checking available models...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"FOUND: {m.name}")
except Exception as e:
    print(f"ERROR: {e}")
    print("\nSOLUTION: Go to https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com and ENABLE the API.")