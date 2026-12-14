from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ClaimPage(BasePage):
    # --- search screen ---
    MODULE = (By.ID, "moduleIdno")
    CARD_ID = (By.ID, "cardid")
    DOA = (By.ID, "doa")
    SEARCH_SUBMIT = (By.XPATH, "/html/body/table[2]/tbody/tr/td/form[2]/table/tbody/tr[5]/td[2]/input")  # TODO: stabilise
    REIMBURSEMENT_BTN = (By.XPATH, "/html/body/table[2]/tbody/tr/td/table[1]/tbody/tr[2]/td[8]/form[1]/input[31]")  # TODO: stabilise

    # --- claim form ---
    CITY = (By.ID, "cityDropdown")
    HOSPITAL_SEARCH = (By.ID, "txt-search")
    DOD = (By.ID, "dod")
    SUB_TYPE = (By.ID, "subType")
    COMPLAINTS = (By.ID, "complaints")
    TOTAL_ESTIMATE = (By.ID, "totalEstimate")
    COMM_BY = (By.ID, "communication_by")
    INTIMATION_DATE = (By.ID, "dateTimeIntimation")
    REMARKS = (By.ID, "communiRemarks")
    ADMISSION_TYPE = (By.ID, "typeOfAdmission")
    LOSS_CODE = (By.ID, "natureOfLossCode")
    CONTACT_NAME = (By.ID, "insuredContactName")
    MOBILE = (By.ID, "insuredMobileNo")
    EMAIL = (By.ID, "insuredEmail")
    GENERATE_BTN = (By.XPATH, "/html/body/table[2]/tbody/tr/td/form/table/tbody/tr[13]/td/input")  # TODO: stabilise

    # --- confirmation ---
    CONF_HOSPITAL = (By.ID, "userhospitalName")
    CONF_ESTIMATE = (By.ID, "usertotalEstimate")
    SUBMIT = (By.ID, "Submit")

    # TODO: verify against the real calendar widget in DevTools
    DONE_BTN = (By.XPATH, "//button[normalize-space()='Done']")

    def search_member(self, module, card_id, doa_day):
        self.select_by_text(self.MODULE, module)
        self.type(self.CARD_ID, card_id)
        self.pick_date(self.DOA, doa_day)
        self.click(self.SEARCH_SUBMIT)

    def open_reimbursement(self):
        self.click(self.REIMBURSEMENT_BTN)

    def fill_claim_form(self, d: dict):
        self.select_by_text(self.CITY, d["city"])
        self.type(self.HOSPITAL_SEARCH, d["hospital"])
        self.pick_date(self.DOA, d["doa_day"], self.DONE_BTN)
        self.pick_date(self.DOD, d["dod_day"], self.DONE_BTN)
        self.select_by_text(self.SUB_TYPE, d["sub_type"])
        self.select_by_value(self.COMPLAINTS, d["complaint"])
        self.type(self.TOTAL_ESTIMATE, d["estimate"])
        self.select_by_text(self.COMM_BY, d["comm_by"])
        self.pick_date(self.INTIMATION_DATE, d["intimation_day"], self.DONE_BTN)
        self.type(self.REMARKS, d["remarks"])
        self.select_by_text(self.ADMISSION_TYPE, d["admission_type"])
        self.select_by_text(self.LOSS_CODE, d["loss_code"])
        self.type(self.CONTACT_NAME, d["contact_name"])
        self.type(self.MOBILE, d["mobile"], clear=True)
        self.type(self.EMAIL, d["email"], clear=True)
        self.click(self.GENERATE_BTN)

    def confirm_and_submit(self, hospital, estimate):
        self.type(self.CONF_HOSPITAL, hospital)
        self.type(self.CONF_ESTIMATE, estimate)
        self.click(self.SUBMIT)
