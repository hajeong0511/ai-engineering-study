from openai import OpenAI

client = OpenAI(
    api_key="식제",
    base_url="https://api.deepseek.com"
)

questions = [
    "김치찌개 만드는 법 알려줘.",
    "김치와 돼지고기, 두부, 대파를 활용해서 맛있는 김치찌개를 만드는 방법을 재료 준비부터 조리 순서까지 자세하게 알려줘."
]

for question in questions:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "user", "content": question}
        ],
        max_tokens=300
    )

    print("\n====================")
    print("질문:", question)
    print("답변:", response.choices[0].message.content)
    print("입력 Token:", response.usage.prompt_tokens)
    print("출력 Token:", response.usage.completion_tokens)
    print("전체 Token:", response.usage.total_tokens)