
# 대화 기록 저장
messages = ["안녕", "오늘 공부할까?", "좋아!"]

print(messages)

messages.append("AI 공부 시작!")

print(messages)
print("총 메시지 개수:", len(messages))


# 챗봇 답변 함수
def get_response(message):

    if message == "안녕":
        return "안녕하세요! 반가워요."

    elif message == "이름":
        return "저는 Python으로 만든 챗봇이에요."

    elif message == "공부":
        return "오늘도 AI Engineering 공부 화이팅!"

    elif message == "배고파":
        return "오늘은 맛있는 계란볶음밥 어때요?"

    elif message == "고마워":
        return "천만에요! 언제든 물어보세요."

    else:
        return "아직 그 질문은 이해하지 못했어요."


# 대화 기록 출력 함수
def show_history():
    print("\n===== 대화 기록 =====")

    for message in messages:
        print(message)

    print("=====================")


# 메인 챗봇 함수
def chatbot():

    print("AI 챗봇을 시작합니다!")
    print("기록을 보려면 '기록', 종료하려면 '종료'를 입력하세요.")

    while True:

        message = input("\n나: ")

        if message == "종료":
            print("챗봇: 다음에 또 만나요!")
            break

        elif message == "기록":
            show_history()
            continue

        response = get_response(message)

        print(f"챗봇: {response}")

        messages.append(f"나: {message}")
        messages.append(f"챗봇: {response}")


if __name__ == "__main__":
    chatbot()
