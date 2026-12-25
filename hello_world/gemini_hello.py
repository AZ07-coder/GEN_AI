from google import genai
from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1",
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "Explain how AI works in a few words"}],
)
print(response.choices[0].message.content)

