import google.generativeai as genai
import os

# Your Key
key = "AIzaSyBOX41SIIOqgKmLaG_Xc0Bl_c2TfGeDc8Y"
genai.configure(api_key=key)

print("Checking available models for your key...")
try:
    models = list(genai.list_models())
    found_any = False
    for m in models:
        # We only want models that can 'generateContent' (Chat models)
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ AVAILABLE: {m.name}")
            found_any = True
            
    if not found_any:
        print("\n❌ NO CHAT MODELS FOUND.")
        print("This means the API is not enabled in your Google Cloud Console.")
        print("Go here and click ENABLE: https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com")
except Exception as e:
    print(f"\n❌ ERROR: {e}")