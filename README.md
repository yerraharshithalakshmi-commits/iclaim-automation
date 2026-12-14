# IClaimReg Automation (Selenium + Python + pytest, POM)

## Setup
    pip install -r requirements.txt
    copy .env.example .env   # then fill in real values

## Run
    pytest -m smoke
    pytest -m regression
    pytest                    # all; HTML report in reports/report.html

## Structure
- conftest.py: driver fixture, logged-in fixture, screenshot on failure
- pages/: BasePage (waits/helpers), LoginPage, ClaimPage
- tests/: test_login.py, test_claim_creation.py
- config/settings.py: loads .env
- utils/: helpers
