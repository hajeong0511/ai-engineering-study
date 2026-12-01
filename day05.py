
# 1. 첫 번째 함수 만들기
def say_hello():
    print("안녕하세요!")
    print("AI 엔지니어링 공부를 시작합니다.")


say_hello()


# 2. 매개변수를 사용하는 함수
def show_ingredients(ingredients):
    print("\n=== 냉장고 재료 ===")

    for ingredient in ingredients:
        print(ingredient)


my_ingredients = ["닭고기", "양파", "감자"]

show_ingredients(my_ingredients)


# 3. AI 요청 데이터 만들기
def make_ai_request(purpose, ingredients):
    request = {
        "purpose": purpose,
        "ingredients": ingredients
    }

    return request


result = make_ai_request(
    "저녁 메뉴 추천",
    ["계란", "두부", "대파"]
)

print("\n=== AI 요청 데이터 ===")
print(result)


# 4. 여러 가지 요청 만들기
result1 = make_ai_request(
    "다이어트 식단 추천",
    ["닭가슴살", "브로콜리", "고구마"]
)

result2 = make_ai_request(
    "간단한 아침 메뉴 추천",
    ["계란", "우유", "식빵"]
)

print("\n=== 첫 번째 요청 ===")
print(result1)

print("\n=== 두 번째 요청 ===")
print(result2)


# 5. AI에게 전달할 문장 만들기
def make_recipe_prompt(ingredients):
    ingredient_text = ", ".join(ingredients)

    prompt = f"다음 재료를 활용해서 맛있는 요리를 추천해 줘: {ingredient_text}"

    return prompt


prompt = make_recipe_prompt(["계란", "양파", "감자"])

print("\n=== AI에게 전달할 문장 ===")
print(prompt)
