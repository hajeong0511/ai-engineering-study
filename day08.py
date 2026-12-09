
from openai import OpenAI
from dotenv import load_dotenv
import os

# 환경변수 불러오기
load_dotenv()

# DeepSeek 연결
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

# 대화 기록
messages = [
    {
        "role": "system",
        "content": "너는 친절한 요리 전문 AI야. 한국어로 답변해 줘."
    }
]

print("=== 나만의 AI 요리 챗봇 ===")
print("궁금한 것을 질문해 보세요.")
print("'종료'를 입력하면 대화가 끝납니다.")

# 대화 반복
while True:

    # 사용자 질문 입력
    user_message = input("\n나: ")

    # 종료 확인
    if user_message == "종료":
        print("AI: 대화를 종료합니다!")
        break

    # 사용자 질문 저장
    messages.append({
        "role": "user",
        "content": user_message
    })

    # AI API 호출
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages
    )

    # AI 답변 추출
    answer = response.choices[0].message.content

    # AI 답변 저장
    messages.append({
        "role": "assistant",
        "content": answer
    })

    # AI 답변 출력
    print("\nAI:", answer)
