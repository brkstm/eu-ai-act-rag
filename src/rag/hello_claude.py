from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic() #API Key

antwort = client.messages.create(
    model="claude-haiku-5-5", 
    max_tokens=300,
    messages=[
        {"role": "user", "content": "Describe the EU AI Act in two sentences."}]
)
print(antwort.content[0].text)
