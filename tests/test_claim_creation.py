import pytest
from pages.claim_page import ClaimPage
from config.settings import CARD_ID

CLAIM_DATA = {
    "city": "NEW DELHI",
    "hospital": "OPD CLAIMS",
    "doa_day": "13",
    "dod_day": "13",
    "sub_type": "OPD Claim",
    "complaint": "Fever(R50.9)",
    "estimate": "50000",
    "comm_by": "Email",
    "intimation_day": "13",
    "remarks": "OK",
    "admission_type": "Emergency",
    "loss_code": "Illness",
    "contact_name": "Harshitha",
    "mobile": "8977945455",
    "email": "test.user@example.com",
}


@pytest.mark.regression
def test_create_opd_reimbursement_claim(logged_in_driver):
    page = ClaimPage(logged_in_driver)
    page.search_member("Corp", CARD_ID, doa_day="15")
    page.open_reimbursement()
    page.fill_claim_form(CLAIM_DATA)
    page.confirm_and_submit("OPD Claims", CLAIM_DATA["estimate"])
    # TODO: assert on the success message / claim number element once identified
