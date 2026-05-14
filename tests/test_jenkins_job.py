from utils.config import Config
from utils.logger import logger


def test_jenkins_accounting_day_switch_job(login_page, job_page):
    """
    End-to-end validation of an accounting day switch job in Jenkins.

    Steps:
    1. Open Jenkins and log in
    2. Navigate to target job page
    3. Trigger a new build
    4. Open latest build console output
    5. Validate execution result and key business log marker
    """

    logger.info("Step 1: Open Jenkins login page")
    login_page.open(Config.BASE_URL)

    logger.info("Step 2: Perform login")
    login_page.login(Config.USERNAME, Config.PASSWORD)

    job_url = f"{Config.BASE_URL}/job/{Config.JOB_NAME}/"

    logger.info("Step 3: Open target job page")
    job_page.open(job_url)

    logger.info("Step 4: Trigger job build")
    job_page.trigger_build(timeout=Config.TIMEOUT)

    logger.info("Step 5: Open latest build console output")
    job_page.open_latest_build_console(timeout=Config.TIMEOUT)

    logger.info("Step 6: Read and validate console logs")
    logs = job_page.get_console_logs()

    assert "Finished: SUCCESS" in logs, "Build did not finish successfully"
    assert Config.EXPECTED_BUSINESS_LOG in logs, (
        f"Expected business log marker not found: {Config.EXPECTED_BUSINESS_LOG}"
    )

    logger.info("Test passed: accounting day switch job validated successfully")
