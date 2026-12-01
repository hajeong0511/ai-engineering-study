
from openai import OpenAI
from dotenv import load_dotenv
import os

# 환경변수 불러오기
load_dotenv()

# DeepSeek API 연결
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

# AI에게 질문하기
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {
            "role": "user",
            "content": "AI 엔지니어가 하는 일을 초보자도 이해하기 쉽게 설명해 줘."
        }
    ]
)

# API 응답 전체 확인
print("=== 응답 전체 ===")

# 응답 데이터 추출하기
answer = response.choices[0].message.content
finish_reason = response.choices[0].finish_reason
model_name = response.model

# 각각 출력하기
print("\n=== 응답 분석 ===")

print("사용한 모델:", model_name)
print("응답 종료 이유:", finish_reason)
print("답변 글자 수:", len(answer))

print("\n=== 실제 AI 답변 ===")
print(answer)


# AI 답변을 텍스트 파일로 저장하기
with open("ai_answer.txt", "w", encoding="utf-8") as file:
    file.write(answer)

print("\nAI 답변을 ai_answer.txt 파일에 저장했어요!")
