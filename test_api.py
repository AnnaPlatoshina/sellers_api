import requests
import json

# Базовый URL API
BASE_URL = "http://127.0.0.1:8000"


def test_api():
    print("=== ТЕСТИРОВАНИЕ API ПРОДАВЦОВ ===\n")

    # 1. Создаем нескольких продавцов
    print("1. Создаем продавцов...")
    sellers_data = [
        {"name": "Иван Петров", "email": "ivan@example.com", "phone": "+79161234567", "city": "Москва"},
        {"name": "Мария Сидорова", "email": "maria@example.com", "phone": "+79169876543", "city": "Санкт-Петербург"},
        {"name": "Алексей Иванов", "email": "alex@example.com", "phone": "+79165554433", "city": "Казань"}
    ]

    for seller in sellers_data:
        response = requests.post(f"{BASE_URL}/sellers/", json=seller)
        print(f"   Создан: {seller['name']} - статус: {response.status_code}")

    print()

    # 2. Получаем всех продавцов (метод A)
    print("2. Получаем всех продавцов...")
    response = requests.get(f"{BASE_URL}/sellers")
    sellers = response.json()
    print(f"   Найдено продавцов: {len(sellers)}")
    for seller in sellers:
        print(f"   - {seller['name']} ({seller['email']})")

    print()

    # 3. Получаем одного продавца (метод C)
    print("3. Получаем первого продавца...")
    first_seller_id = sellers[0]['id']
    response = requests.get(f"{BASE_URL}/sellers/{first_seller_id}")
    seller = response.json()
    print(f"   Продавец: {seller['name']}, телефон: {seller['phone']}")

    print()

    # 4. Обновляем продавца (метод B)
    print("4. Обновляем данные продавца...")
    update_data = {"phone": "+79160000000", "city": "Новосибирск"}
    response = requests.put(f"{BASE_URL}/sellers/{first_seller_id}/update", json=update_data)
    updated_seller = response.json()
    print(f"   Обновлен: {updated_seller['name']}")
    print(f"   Новый телефон: {updated_seller['phone']}")
    print(f"   Новый город: {updated_seller['city']}")

    print("\n=== ТЕСТИРОВАНИЕ ЗАВЕРШЕНО ===")


if __name__ == "__main__":
    test_api()