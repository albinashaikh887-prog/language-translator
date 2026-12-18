import requests

print("--- Language Translation Tool ---")

text = input("Enter text to translate:")
target = input("Enter target language code (e.g. hi,mr,en,fr):")

codes = {"hi": "hi-IN","mr": "mr-IN", "en": "en-GB","fr": "fr-FR"}
target_full = codes.get(target,target)

url = f"https://api.mymemory.translated.net/get?q={text}&langpair=en|{target_full}"
data = requests.get(url).json()
translated = data["responseData"]["translatedText"]

print("Translated Text:",translated)