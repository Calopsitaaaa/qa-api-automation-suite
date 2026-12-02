import requests


class TestAuthAPI:
    def test_login_with_invalid_credentials_returns_400(self, base_url, default_headers):
        payload = {"username": "invalid_user", "password": "wrong_password"}
        response = requests.post(
            f"{base_url}/auth/login", json=payload, headers=default_headers
        )

        assert response.status_code == 400
        assert "message" in response.json()

    def test_login_with_empty_body_returns_400(self, base_url, default_headers):
        response = requests.post(
            f"{base_url}/auth/login", json={}, headers=default_headers
        )

        assert response.status_code == 400

    def test_access_protected_route_without_token_returns_401(self, base_url):
        response = requests.get(f"{base_url}/auth/me")

        assert response.status_code == 401
