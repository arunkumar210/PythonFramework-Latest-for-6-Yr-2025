import pytest

@pytest.mark.parametrize("user_key", ["valid_login", "invalid_login"])
def test_login_with_json(login_page, json_data, user_key):
    user = json_data[user_key]
    login_page.open()
    login_page.login(user["username"], user["password"])