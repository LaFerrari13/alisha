from openai import AzureOpenAI
from openai.types.chat.chat_completion_chunk import ChatCompletionChunk

# ====== CONFIG ======
endpoint = "https://vansh-mbsd06p9-eastus2.cognitiveservices.azure.com/"
api_version = "2024-12-01-preview"
deployment = "gpt-5-nano"

# ====== CLIENT SETUP ======
client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=subscription_key,
)

# ====== STREAM REQUEST ======
with client.chat.completions.stream(
    model=deployment,
    messages=[
        {
            "role": "system",
            "content": "You are a concise CLI assistant. Keep answers short."
        },
        {
            "role": "user",
            "content": "What's the command to enable the postgreSQL service on arch linux?"
        }
    ],
    max_completion_tokens=500
) as stream:
    for event in stream:
        if event.type == "chunk" and isinstance(event.chunk, ChatCompletionChunk):
            choice = event.chunk.choices[0]
            if choice.delta and choice.delta.content:
                print(choice.delta.content, end="", flush=True)

    # print("\n--- Generation complete ---")
