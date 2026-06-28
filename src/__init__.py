import os
from dotenv import load_dotenv
load_dotenv()

from crewai import LLM

llm = LLM(
    model="hosted_vllm/llama-3.2-1b-instruct",
    base_url="http://192.168.58.104:1234/v1",
    api_key="sk-lm-XKfnJvbI:KgVKpARYUfSHgJIxzOBg"
)

response = llm.call([{"role": "user", "content": "Say hello in one sentence."}])
print(response)