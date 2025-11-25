from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from utils.helper import get_base_url
class LoginPage:
    def __init__(self,driver:WebDriver):
        self.driver_new=driver
        self.url=f"{get_base_url()}/login"
        self.username_input=(By.XPATH,"//input[@placeholder='Enter Username']")
        self.password_input=(By.XPATH,"//input[@placeholder='Enter Password']")
        self.login_button=(By.XPATH,"//button[contains(text(), 'Login')]")
        self.error_message = (By.CSS_SELECTOR, "div[matsnackbarlabel]")

    def open(self):
        self.driver_new.get(self.url)

    

    def login(self,user: str, passwrd: str):
        self.driver_new.find_element(*self.username_input).clear()
        self.driver_new.find_element(*self.username_input).send_keys(user)
        self.driver_new.find_element(*self.password_input).clear()
        self.driver_new.find_element(*self.password_input).send_keys(passwrd)
        self.driver_new.find_element(*self.login_button).click()

    def get_error_message(self, timeout: int = 5):
        """Wait for and return snackbar error message if it appears."""
        try:
            element = WebDriverWait(self.driver_new, timeout).until( # type: ignore
                EC.visibility_of_element_located(self.error_message) # type: ignore
            )
            return element.text.strip()
        except Exception:
            return None


        