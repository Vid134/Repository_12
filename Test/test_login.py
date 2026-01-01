import openpyxl       ##imports openpyxl library to read/write excel files
import pytest        ##imports the pytest framework to run the automated tests
from Page.login_page import LoginPage            ####Imports the Loginpage class from the page object folder

file_path = ".\Testdata\excel_task.xlsx"    ##path to excel file that contains login data
url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"    ##url of the page for testing

@pytest.mark.parametrize("i", range(2, 7))   # Rows 2 to 6
def test_login_ddt(setup, i):         ##data driven testing each run picks one roe from excel where
    driver = setup                     #i=1,2,3,4,5,6 setup= selenium driver fixture
    driver.get(url)                     ##i=current row number from excel  get url opens the login page

    workbook = openpyxl.load_workbook(file_path)       ##opens the excel file so we can read/write data
    sheet = workbook.active                              ##selects the first active sheet in excel

    username = sheet.cell(i, 2).value     ##reads username and password from row i
    password = sheet.cell(i, 3).value      ##column2 and 3

##creating pom and performing login
    login = LoginPage(driver)      ##creating an object for login page class
    login.enter_username(username)    ##send username into textbox
    login.enter_password(password)     ##send password in to textbox
    login.click_login()                     ##click the login button

    if login.verify_login_successful():    ##calling function from pom that checks if login passed
        sheet.cell(i, 7).value = "PASS"    ##writes pass in excel sheet at column 5
    else:
        sheet.cell(i, 7).value = "FAIL"     ##if login fails writes fail in excel

    print("result of row:" ,i)
    workbook.save(file_path)  ##saves updated excel file with the result
    print("saved ")
    driver.quit()                                 ##closes browser after each iteration

