from requests import Response
from utils.asserting import Asserts
from utils.api import GoogleMapsApi


# Класс с тестами
class TestCreatePlace:
    # Тест создания нового места
    def test_create_new_place(self):
        # Объект класса Google Maps API
        gmapi = GoogleMapsApi()
        # Объект класса Asserts
        assertion = Asserts()

        # Вызов метода создания нового места
        print("\nМетод POST")
        result_post: Response = gmapi.create_new_place()
        print(result_post.json())
        # Проверка статус кода
        assertion.assert_status_code(result_post.status_code, 200)

        # Вызов метода получения данных о месте по place_id
        print("\nМетод Get после Post")
        result_get: Response = gmapi.get_place_by_place_id(result_post.json()["place_id"])
        # Проверка статус кода
        assertion.assert_status_code(result_get.status_code, 200)

        # Вызов метода обновления данных о месте по place_id
        print("\nМетод Put")
        result_put: Response = gmapi.update_place_by_place_id(result_post.json()["place_id"])
        # Проверка статус кода
        assertion.assert_status_code(result_put.status_code, 200)

        # Вызов метода получения данных о месте по place_id
        print("\nМетод Get после Put")
        result_get: Response = gmapi.get_place_by_place_id(result_post.json()["place_id"])
        # Проверка статус кода
        assertion.assert_status_code(result_get.status_code, 200)

        # Вызов метода обновления данных о месте по place_id
        print("\nМетод Delete")
        result_delete: Response = gmapi.delete_place_by_place_id(result_post.json()["place_id"])
        # Проверка статус кода
        assertion.assert_status_code(result_delete.status_code, 200)

        # Вызов метода получения данных о месте по place_id
        print("\nМетод Get после Delete")
        result_get: Response = gmapi.get_place_by_place_id(result_post.json()["place_id"])
        # Проверка статус кода
        assertion.assert_status_code(result_get.status_code, 404)
