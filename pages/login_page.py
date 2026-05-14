from utils.logger import logger


class LoginPage:
    """
    Page Object for Jenkins login page.
    Responsible only for login-related actions.
    """

    def __init__(self, page):
        self.page = page
        self.username_input = page.locator("#j_username")
        self.password_input = page.locator("input[name='j_password']")
        self.login_button = page.locator("button[name='Submit']")

    def open(self, url: str):
        logger.info(f"Opening Jenkins login page: {url}")
        self.page.goto(url, wait_until="domcontentloaded")

    def login(self, username: str, password: str):
        logger.info(f"Logging in with username: {username}")
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        logger.info("Login submitted")
