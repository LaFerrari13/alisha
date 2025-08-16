import os
from openai import AzureOpenAI

endpoint = "https://vansh-mbsd06p9-eastus2.cognitiveservices.azure.com/"
deployment = "gpt-5-nano"
api_version = "2024-12-01-preview"

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=subscription_key,
)

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a concise terminal AI assistant. "
        },
        {
            "role": "user",
            "content": "Is jackfruit a fruit or a vegetable?"
        }
    ],
    max_completion_tokens=500,  # MUCH smaller than 2000
    model=deployment
)

print(response.choices[0].message.content.strip())
