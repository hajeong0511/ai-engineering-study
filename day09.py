
from openai import OpenAI
from dotenv import load_dotenv
import os
import json

# 환경변수 불러오기
load_dotenv()

# DeepSeek 연결
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

# 대화 기록 파일
HISTORY_FILE = "chat_history.json"


# 대화 기록 불러오기
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return [
        {
            "role": "system",
            "content": "너는 친절한 요리 전문 AI야. 한국어로 답변해 줘."
        }
    ]


# 대화 기록 저장하기
def save_history(messages):
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, ensure_ascii=False, indent=4)


# 기존 대화 기록 불러오기
messages = load_history()

print("=== AI 요리 챗봇 ===")
print("이전 대화 기록을 불러왔습니다.")
print("'종료'를 입력하면 대화가 끝납니다.")

# 챗봇 실행
while True:

    user_message = input("\n나: ")

    if user_message == "종료":
        print("AI: 대화를 종료합니다!")
        break

    # 사용자 질문 추가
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

    # AI 답변 추가
    messages.append({
        "role": "assistant",
        "content": answer
    })

    print("\nAI:", answer)

    # 대화 기록 자동 저장
    save_history(messages)

    print("(대화 기록 저장 완료)")
