from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="YOUR_API_KEY_HERE"
)

def convert_code(code):
    completion = client.chat.completions.create(
        model="qwen/qwen3-coder-480b-a35b-instruct",
        messages=[
            {
                "role": "user",
                "content": f"""
Clean and optimize the following code WITHOUT changing its programming language.

Instructions:
- Remove comments
- Remove unused functions
- Improve readability
- Keep only core logic
- DO NOT convert language

Code:
{code}
"""
            }
        ],
        temperature=0.2,
        top_p=0.8,
        max_tokens=1024,
        stream=False
    )

    return completion.choices[0].message.content