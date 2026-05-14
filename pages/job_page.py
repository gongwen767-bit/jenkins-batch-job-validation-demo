from utils.logger import logger


class JobPage:
    """
    Page Object for Jenkins job page and console output page.
    """

    def __init__(self, page):
        self.page = page
        self.build_now_button = page.locator("a[href$='build?delay=0sec']").first
        self.console_output_link = page.locator("a[href*='console']").first
        self.console_log_block = page.locator("pre")

    def open(self, job_url: str):
        logger.info(f"Opening Jenkins job page: {job_url}")
        self.page.goto(job_url, wait_until="domcontentloaded")

    def trigger_build(self, timeout: int = 10000):
        logger.info("Triggering Jenkins build")
        self.build_now_button.wait_for(state="visible", timeout=timeout)
        self.build_now_button.click()
        self.page.wait_for_timeout(3000)
        logger.info("Build triggered")

    def open_latest_build_console(self, timeout: int = 10000):
        logger.info("Opening latest build from build history")

        latest_build_link = self.page.locator("a[href*='/job/'][href$='/']").filter(
            has_text="#"
        ).first

        latest_build_link.wait_for(state="visible", timeout=timeout)
        latest_build_link.click()

        logger.info("Opening console output page")
        self.console_output_link.wait_for(state="visible", timeout=timeout)
        self.console_output_link.click()

        self.console_log_block.wait_for(state="visible", timeout=timeout)
        logger.info("Console log block is visible")

    def get_console_logs(self) -> str:
        logger.info("Reading console logs")
        logs = self.console_log_block.inner_text()
        logger.info("Console logs retrieved successfully")
        return logs
