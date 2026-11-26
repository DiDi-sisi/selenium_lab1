import pytest
from pages.login_page import LoginPage
from pages.checkboxes_page import CheckboxesPage
from pages.add_remove_page import AddRemovePage

BASE_URL = "https://the-internet.herokuapp.com"



def test_successful_login(browser): 
    page = LoginPage(browser)
    page.open(f"{BASE_URL}/login")
    page.login("tomsmith", "SuperSecretPassword!")
    
    assert "You logged into a secure area!" in page.get_flash_message()

def test_invalid_password(browser):
        page = LoginPage(browser)
    page.open(f"{BASE_URL}/login")
    page.login("tomsmith", "WrongPassword")
    
    assert "Your password is invalid!" in page.get_flash_message()

def test_empty_fields(browser):
    page = LoginPage(browser)
    page.open(f"{BASE_URL}/login")
    page.login("", "")
    
    assert "Your username is invalid!" in page.get_flash_message()

def test_logout(browser):
    page = LoginPage(browser)
    page.open(f"{BASE_URL}/login")
    page.login("tomsmith", "SuperSecretPassword!")
    page.logout()
    
    assert "You logged out of the secure area!" in page.get_flash_message()




def test_check_first_checkbox(browser):
    page = CheckboxesPage(browser)
    page.open(f"{BASE_URL}/checkboxes")
    
    page.check_first_checkbox()
    assert page.is_first_checkbox_selected() is True

def test_uncheck_first_checkbox(browser):
    page = CheckboxesPage(browser)
    page.open(f"{BASE_URL}/checkboxes")
    
    
    page.check_first_checkbox()
    page.uncheck_first_checkbox()
    
    assert page.is_first_checkbox_selected() is False




def test_add_element(browser):
    page = AddRemovePage(browser)
    page.open(f"{BASE_URL}/add_remove_elements/")
    
    assert page.get_delete_buttons_count() == 0
    page.add_element()
    
    assert page.get_delete_buttons_count() == 1

def test_delete_element(browser):
    page = AddRemovePage(browser)
    page.open(f"{BASE_URL}/add_remove_elements/")
    
    page.add_element()
    page.delete_element()
    
    assert page.get_delete_buttons_count() == 0

def test_add_multiple_elements(browser):
    page = AddRemovePage(browser)
    page.open(f"{BASE_URL}/add_remove_elements/")
    
    for _ in range(3):
        page.add_element()
        
    assert page.get_delete_buttons_count() == 3