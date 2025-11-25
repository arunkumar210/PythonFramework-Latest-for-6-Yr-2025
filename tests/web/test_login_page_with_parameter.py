def test_login_web(login_page):
    login_page.open()
    login_page.login("test1","test2")
