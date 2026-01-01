# Repository_12
Data driven testing framework
Project Title-
Login Automation Using Data-Driven Testing Framework (DDTF), Page Object Model (POM), PyTest & Excel

Objective-
To automate login functionality for OrangeHRM Demo website using:
1.Data-Driven Testing Framework
2.Page Object Model (POM)
3.Explicit Wait & Expected Conditions
4.PyTest
5.Excel Integration using OpenPyXL

Tools & Technologies Used 

Category and Tools:
1.Programming Language - Python
2.Automation Tool - selenium WebDriver
3.Test framework - Pytest
4.Excel Library - openpyxl
5.Design Pattern - Page object model
6.Browser - chrome


Test Scenario:
Automated login to OrangeHRM Demo Portal using multiple credential sets stored in Excel.

Test Website:
https://opensource-
demo.orangehrmlive.com/web/index.php/auth/login


Page Object Model (POM)

File: login_page.py

It includes:
Method and Functionality:
1.enter_username()- Enter username from Excel
2.enter_password()- Enter password
3.click_login()- Click login button
4.verify_login_successful() - Checks login using profile image


Note:Explicit wait used in every method
No time.sleep()


Test Execution Logic

File: test_login.py
1.Reads data row-by-row from Excel
2.Runs test 5 times using @pytest.mark.parametrize
3.Writes PASS or FAIL result to Excel
4.Saves workbook for each iteration
5.Closes browser each time to avoid interference

Test Result Output:

Execution Row - Result
All 5 Tests - PASSED


Conclusion:
This project successfully demonstrates an industry-standard web automation testing 
framework combining POM + DDT + PyTest.
The test script dynamically uses input from Excel and stores execution results back into
Excel, improving flexibility & reusability.


