"""HTTP-клиент над requests: единая точка запросов + логирование в Allure."""
import allure
import requests

from config.settings import BASE_URL, REQUEST_TIMEOUT


class ApiClient:
    def __init__(self, base_url: str = BASE_URL) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{path}"
        with allure.step(f"{method.upper()} {path}"):
            response = self.session.request(method, url, timeout=REQUEST_TIMEOUT, **kwargs)
            allure.attach(
                f"URL: {url}\nStatus: {response.status_code}\n\n{response.text}",
                name="HTTP response",
                attachment_type=allure.attachment_type.TEXT,
            )
            return response

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs) -> requests.Response:
        return self.request("PUT", path, **kwargs)

    def patch(self, path: str, **kwargs) -> requests.Response:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.request("DELETE", path, **kwargs)
