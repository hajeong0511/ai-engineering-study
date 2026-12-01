
import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. .env 파일에서 API 키 불러오기
load_dotenv()

api_key = os.getenv("DEEPSEEK_API_KEY")

# 2. API 키 확인
if not api_key:
    raise ValueError("DeepSeek API 키를 찾을 수 없습니다.")

# 3. DeepSeek API 연결
client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

# 4. AI에게 질문 보내기

ingredients = input("냉장고에 있는 재료를 입력해 주세요: ")

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {
            "role": "system",
            "content": "너는 친절한 요리 추천 AI야."
        },
        {
            "role": "user",
            "content": f"{ingredients}로 만들 수 있는 저녁 메뉴를 추천해 줘."
        }
    ],
    max_tokens=500,
    extra_body={
        "thinking": {
            "type": "disabled"
        }
    }
)


# 5. AI 답변 출력하기
answer = response.choices[0].message.content

print("\n=== DeepSeek AI 답변 ===")
print(repr(response.choices[0].message.content))