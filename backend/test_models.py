from google import genai

client = genai.Client(api_key="AIzaSyCcJ61eFUXdMSrY5P8W-Ngj7PyvNwNuaIc")

for model in client.models.list():
    print(model.name)