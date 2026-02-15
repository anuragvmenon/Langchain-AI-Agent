import requests
import os

# Your specific key
API_KEY = "AIzaSyBOX41SIIOqgKmLaG_Xc0Bl_c2TfGeDc8Y"

print(f"--- DIAGNOSING GOOGLE API KEY ---")
print(f"Checking key: {API_KEY[:10]}...")

# 1. Test connection to Google
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("\n✅ SUCCESS! The API is enabled.")
    print("Here are the models you are allowed to use:")
    
    valid_models = []
    if 'models' in data:
        for m in data['models']:
            # We only want models that can generate content
            if "generateContent" in m.get('supportedGenerationMethods', []):
                clean_name = m['name'].replace("models/", "")
                print(f"  - {clean_name}")
                valid_models.append(clean_name)
    
    if valid_models:
        print(f"\n>>> ACTION: Go to api/agent.py and change line 22 to:")
        print(f'    model="{valid_models[0]}",')
    else:
        print("\n❌ WEIRD. API works but no chat models found.")
        
else:
    print(f"\n❌ FAILURE (Error {response.status_code})")
    print("Google says:", response.text)
    print("\n>>> SOLUTION:")
    if "API_KEY_INVALID" in response.text:
        print("Your Key is deleted or wrong. Generate a new one.")
    elif "PERMISSION_DENIED" in response.text or "Not Found" in response.text:
        print("You DID NOT enable the API correctly.")
        print("1. Go here: https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com")
        print("2. Select the project that owns key 'AIzaSyBOX...'")
        print("3. Click ENABLE. If it says Enabled, click MANAGE -> Disable, then Enable again.")