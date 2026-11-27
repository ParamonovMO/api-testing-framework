"""Тесты ресурса /users: справочник пользователей."""
import allure
import jsonschema
import pytest


@allure.feature("Users")
class TestUsers:
    @allure.title("Список пользователей: 200, 10 записей, каждая по схеме")
    def test_get_all_users(self, api, load_schema):
        response = api.get("/users")
        assert response.status_code == 200

        users = response.json()
        assert len(users) == 10
        schema = load_schema("user")
        for user in users:
            jsonschema.validate(user, schema)

    @allure.title("Пользователь №{user_id}: email валиден, есть адрес и компания")
    @pytest.mark.parametrize("user_id", [1, 7])
    def test_get_user_by_id(self, api, user_id, load_schema):
        response = api.get(f"/users/{user_id}")
        assert response.status_code == 200

        user = response.json()
        jsonschema.validate(user, load_schema("user"))
        assert "@" in user["email"]
        assert user["address"]["city"]
        assert user["company"]["name"]

    @allure.title("Несуществующий пользователь возвращает 404")
    def test_get_nonexistent_user(self, api):
        response = api.get("/users/999999")
        assert response.status_code == 404
