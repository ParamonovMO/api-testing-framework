"""Тесты ресурса /posts: чтение, создание, обновление, удаление."""
import allure
import jsonschema
import pytest

POST_SCHEMA = "post"


@allure.feature("Posts")
class TestPosts:
    @allure.title("Список постов: 200, 100 записей, каждая соответствует схеме")
    def test_get_all_posts(self, api, load_schema):
        response = api.get("/posts")
        assert response.status_code == 200

        posts = response.json()
        assert len(posts) == 100
        schema = load_schema(POST_SCHEMA)
        for post in posts:
            jsonschema.validate(post, schema)

    @allure.title("Пост №{post_id} доступен, id совпадает, структура по схеме")
    @pytest.mark.parametrize("post_id", [1, 55, 100])
    def test_get_post_by_id(self, api, post_id, load_schema):
        response = api.get(f"/posts/{post_id}")
        assert response.status_code == 200

        post = response.json()
        jsonschema.validate(post, load_schema(POST_SCHEMA))
        assert post["id"] == post_id

    @allure.title("Несуществующий пост возвращает 404 и пустой объект")
    def test_get_nonexistent_post(self, api):
        response = api.get("/posts/999999")
        assert response.status_code == 404
        assert response.json() == {}

    @allure.title("Создание поста: 201 и корректный ответ с новым id")
    def test_create_post(self, api, load_schema):
        payload = {"userId": 1, "title": "API test post", "body": "Created by automated test"}
        response = api.post("/posts", json=payload)
        assert response.status_code == 201

        created = response.json()
        assert created["id"] == 101
        assert created["title"] == payload["title"]
        assert created["userId"] == payload["userId"]

    @allure.title("Полное обновление поста через PUT: 200 и новые данные")
    def test_update_post_put(self, api):
        payload = {"userId": 1, "id": 1, "title": "updated title", "body": "updated body"}
        response = api.put("/posts/1", json=payload)
        assert response.status_code == 200
        assert response.json()["title"] == payload["title"]

    @allure.title("Частичное обновление через PATCH: 200, title изменён")
    def test_update_post_patch(self, api):
        response = api.patch("/posts/1", json={"title": "patched title"})
        assert response.status_code == 200
        assert response.json()["title"] == "patched title"

    @allure.title("Удаление поста: 200")
    def test_delete_post(self, api):
        response = api.delete("/posts/1")
        assert response.status_code == 200
