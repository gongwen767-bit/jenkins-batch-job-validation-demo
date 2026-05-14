# Accounting Day Switch Job Validation Demo

A lightweight UI automation demo built with **Python + Pytest + Playwright**, designed to simulate the validation of a **banking accounting-day switch workflow** on a public job platform.

Since my real work involves an internal job orchestration platform that cannot be shown publicly, I recreated a similar scenario in **Jenkins** and automated the end-to-end flow of:

- logging into the platform
- opening a target batch job
- triggering a new build
- opening the latest execution record
- reading console logs
- validating key execution and business markers

---

## 1. Project Background

In banking systems, many operational processes are not exposed through public APIs or standard front-end pages.  
Instead, they are triggered and monitored through internal job platforms.

One example is an **accounting-day switch workflow**, where the system does not switch directly.  
It first requires **pre-validation** between the accounting date table and the calendar table, and the next accounting-date parameters must align with the data received from the core system.

Because the internal platform cannot be demonstrated publicly, this project uses **Jenkins** to simulate a similar workflow and focuses on the **testing logic**, rather than Jenkins administration itself.

---

## 2. Demo Scenario

This demo simulates a banking **accounting-day switch job** with the following console log flow:

- `Accounting day switch process started`
- `Loading calendar parameters from core system`
- `Validating accounting date table against calendar table`
- `Checking next accounting date parameter mapping`
- `Accounting date validation passed`
- `Switching accounting date`
- `Refreshing downstream accounting snapshot`
- `Accounting day switch completed`
- `Finished: SUCCESS`

The automated test validates that:

1. the Jenkins job is triggered successfully
2. the latest build can be opened
3. the console output is retrievable
4. the build finished successfully
5. the key business validation marker appears in the logs

---

## 3. Tech Stack

- **Python 3.9**
- **Pytest**
- **Playwright**
- **Jenkins**
- **Page Object Model (POM)**

---

## 4. Project Structure

```text
accounting_day_switch_job_validation_demo/
├── artifacts/
│   ├── logs/
│   └── screenshots/
├── pages/
│   ├── login_page.py
│   └── job_page.py
├── tests/
│   └── test_jenkins_job.py
├── utils/
│   ├── config.py
│   └── logger.py
├── conftest.py
└── requirements.txt
```

---

## 5. Test Flow

The automated test follows this sequence:

1. Open Jenkins login page
2. Log in with valid credentials
3. Navigate to the target job page
4. Trigger a new build
5. Open the latest build from build history
6. Open the console output page
7. Read console logs
8. Validate:
- `Finished: SUCCESS`
- `Accounting date validation passed`

---
## 6. Key Design Points

### Page Object Model

The project separates page-level actions into dedicated page objects:

- `LoginPage` handles login-related actions
- `JobPage` handles job triggering and console log retrieval

This makes the test case cleaner and easier to maintain.

### Log-Based Validation

Instead of only checking UI state, the test validates backend-oriented execution through console log markers, which is closer to real operational workflow testing in banking systems.

### Failure Evidence Capture

If a test fails, the framework automatically captures a screenshot and stores it under:

```text
artifacts/screenshots/
Execution logs are also saved under:
artifacts/logs/
```
### Lightweight but Practical

This demo intentionally stays lightweight.  
It is not designed to be a full CI framework, but rather a focused and demonstrable example of:

- UI automation
- job-platform workflow testing
- execution monitoring
- business-log verification
---

## 7. Configuration

The following values are configured in `utils/config.py`:

- `BASE_URL`
- `JENKINS_USERNAME`
- `JENKINS_PASSWORD`
- `JOB_NAME`
- `TIMEOUT`
- `EXPECTED_BUSINESS_LOG`

Example:

```python
JOB_NAME = "accounting_day_switch_job"
EXPECTED_BUSINESS_LOG = "Accounting date validation passed"
```
Sensitive values such as Jenkins username and password can be supplied through environment variables:
```bash
JENKINS_USERNAME=your_username
JENKINS_PASSWORD=your_password
```
---

## 8. How to Run

### Install dependencies

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

### Run the test
```bash
pytest -s
```
## Demo Screenshots

### Jenkins Job Page
The Jenkins job page shows the target accounting-day switch job and the recent build history.
![Jenkins Job Page](./images/job-page.png)

### Console Output
The console output shows the execution flow and key business validation markers, including Accounting date validation passed and Finished: SUCCESS.
![Console Output](./images/console-output.png)
---

## 9. Sample Validation Logic

The core assertions are:

```python
assert "Finished: SUCCESS" in logs
assert "Accounting date validation passed" in logs
```
This ensures both:
- technical execution success
- business-rule validation success

## 10. Why I Built This Demo

My main automation project is API testing, and I also built a separate pandas-based data comparison demo for financial reconciliation scenarios.

This Playwright project serves as a supplementary demo to show that I can also handle:

- platform-based workflow automation
- job execution monitoring
- operational testing flows
- log-based verification in backend-heavy systems

## 11. Possible Future Enhancements

If extended further, this demo could be improved by adding:

- more robust Jenkins-specific locators
- report generation, such as HTML or Allure
- environment-variable-based secret management
- CI pipeline execution
- API or database validation integration

For the current purpose, the project is intentionally kept small, focused, and interview-friendly.

## 12. Summary

This demo is a compact example of how UI automation can be used to validate backend operational workflows rather than only front-end behavior.

It demonstrates:

- Playwright automation with Pytest
- Page Object Model design
- Jenkins job triggering and monitoring
- console log retrieval
- business-step validation
- failure screenshot capture

It is designed as a public, portfolio-friendly substitute for an internal banking job-platform testing scenario.



