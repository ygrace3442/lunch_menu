import random

def recommend_lunch():
    french = ['파스타', '피자', '리조또']
    chinese = ['짜장면', '마라탕', '마라샹궈']
    korean = ['비빔밥', '떡볶이', '고등어구이']

    print("🍽 점심 메뉴 추천기 🍽")
    print("1. 양식")
    print("2. 중식")
    print("3. 한식")

    choice = input("원하는 음식 종류의 번호를 선택하세요 (1/2/3): ")

    if choice == "1":
        menu = random.choice(french)
        category = "양식"
    elif choice == "2":
        menu = random.choice(chinese)
        category = "중식"
    elif choice == "3":
        menu = random.choice(korean)
        category = "한식"
    else:
        print("❌ 잘못된 선택입니다.")
        return

    print(f"👉 오늘의 {category} 추천 메뉴는 **{menu}** 입니다!")

if __name__ == "__main__":
    recommend_lunch()
