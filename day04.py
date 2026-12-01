
import json

# 1. AI에게 전달할 데이터 만들기
request_data = {
    "ingredients": ["닭고기", "감자", "양파"],
    "purpose": "다이어트 식단 추천",
    "servings": 2
}

# 2. Python 데이터를 JSON 문자열로 변환
json_data = json.dumps(
    request_data,
    ensure_ascii=False,
    indent=2
)

print("=== JSON 데이터 ===")
print(json_data)

# 3. JSON 문자열을 다시 Python 데이터로 변환
parsed_data = json.loads(json_data)

print("\n=== 데이터 확인 ===")
print(parsed_data["ingredients"])
print(parsed_data["purpose"])
print(parsed_data["servings"])


# 4. JSON 파일로 저장하기
with open("recipe.json1", "w", encoding="utf-8") as file:
    json.dump(request_data, file, ensure_ascii=False, indent=2)

print("\nrecipe.json 파일 저장 완료!")

# 5. JSON 파일 읽어오기
with open("recipe.json", "r", encoding="utf-8") as file:
    saved_data = json.load(file)

print("\n=== 저장된 레시피 불러오기 ===")
print("재료:", saved_data["ingredients"])
print("목적:", saved_data["purpose"])
print("인원:", saved_data["servings"])