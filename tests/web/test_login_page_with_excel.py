def test_login_with_excel(login_page, excel_data):
    """Run login for all users from Excel (no assertions, just execution)."""
    for user1 in excel_data:
        username1 = user1["username"]
        password1 = user1["password"]

        login_page.open()
        login_page.login(username1, password1)