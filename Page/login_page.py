from selenium.webdriver.common.by import By  ##imports the modules which helps locate elements on webpage
from selenium.webdriver.support.ui import WebDriverWait ##webdriver wait will wait until the element appears
from selenium.webdriver.support import expected_conditions as EC  ##EC helps in checking elements which is clickable

##Creating page class for login page
class LoginPage:
##defines a class representing functions and elements of login page

##Locators-------------------
    username_txt = (By.NAME, "username")    ##its the locator for username input field using name
    password_txt = (By.NAME, "password")     ##its the locator for password input field using name
    login_btn = (By.XPATH, "//button[@type='submit']")      ##locator for login button using xpath
    profile_logo = (By.XPATH, "//img[@alt='profile picture']")    ##locator of logo using xpath

    def __init__(self, driver):  ##constructor to initialise webdriver
        self.driver = driver  ##stores it so methods can use it

##creates a method so we can type username from testdata
    def enter_username(self, username):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username_txt)    ####wait until username is visible
        ).send_keys(username)                                      ##give a username

    def enter_password(self, password):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.password_txt)     ####wait until password is visible
        ).send_keys(password)                                        ##give a password

    def click_login(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_btn)               #wait until login button becomes clickable
        ).click()                                                    ##click the login button

    def verify_login_successful(self):
        try:
            WebDriverWait(self.driver, 5).until(             ##try checking if login works
                EC.presence_of_element_located(self.profile_logo)    ##if profile picture appears login succesful
            )
            return True                                               ##returns true
        except:                                                     ##if profile picture npot found then login faiked
            return False                                                 #3returns false
