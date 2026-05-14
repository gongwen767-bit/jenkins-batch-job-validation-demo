import os


class Config:
    BASE_URL = os.getenv("BASE_URL", "http://localhost:8080")
    USERNAME = os.getenv("JENKINS_USERNAME", "your_jenkins_username")
    PASSWORD = os.getenv("JENKINS_PASSWORD", "your_jenkins_password")
    JOB_NAME = os.getenv("JOB_NAME", "accounting_day_switch_job")
    TIMEOUT = int(os.getenv("TIMEOUT", "10000"))
    EXPECTED_BUSINESS_LOG = os.getenv(
        "EXPECTED_BUSINESS_LOG",
        "Accounting date validation passed"
    )
