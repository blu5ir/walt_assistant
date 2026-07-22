from src.walter.providers.custom_openai import CustomOpenAIProvider
from src.walter.providers.base import Message

provider = CustomOpenAIProvider(model="auto/claude-opus")
print("Provider instantiated.")
try:
    print("Sending request...")
    res = provider.chat([Message(role="user", content="Test Connection")], stream=False)
    print(f"Result: {res}")
except Exception as e:
    print(f"Error: {e}")
