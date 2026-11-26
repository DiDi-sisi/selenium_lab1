from selenium.webdriver.common.by import By
from .base_page import BasePage

class AddRemovePage(BasePage):
    
    ADD_BUTTON = (By.XPATH, "//button[text()='Add Element']") 
    DELETE_BUTTON = (By.CLASS_NAME, "added-manually")         
    
    DELETE_BUTTON_LINK_TEXT = (By.XPATH, "//button[contains(text(), 'Delete')]") 

    def add_element(self):
        self.click(self.ADD_BUTTON)

    def delete_element(self):
        self.click(self.DELETE_BUTTON)

    def get_delete_buttons_count(self):
        
        return len(self.driver.find_elements(*self.DELETE_BUTTON))