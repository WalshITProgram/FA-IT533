
import json

def valid_characters ( allowed_name_characters, Valid_symbol, forbidden_characters = False ):
    
    forbidden_characters = "!\"'#$%^&*()=+,<>/?;:[]{}\\@_"
  
    for letter in allowed_name_characters:
        
        if letter in forbidden_characters and letter not in Valid_symbol:
            return False

        if forbidden_characters:

            if not (
                (letter.isalpha() and (letter.upper() or letter.lower()))
                and ("a" <= letter <= "z" or "A" <= letter <= "Z")
            ) and (letter not in Valid_symbol):
                return False

        else:
            if not (
                (letter.isalnum() and (letter.upper() or letter.lower()))
                or letter in Valid_symbol
            ) or (letter in forbidden_characters and letter not in Valid_symbol):
                return False

    return True

def employees ():


 def valid_ID():
    
    print("\n    1. Employee ID ")

    Employee_ID_invalid = False

    while not Employee_ID_invalid:

        Employee_ID = input("Enter Employee ID : ")

        if Employee_ID:

            try:
                int(Employee_ID)

                if 1 <= len(Employee_ID) <= 7:

                    print("Your Employee ID is:" + Employee_ID)

                    Employee_ID_invalid = True

                else:
                    print(
                        "You entered an invalid Employee ID! Please try again: "
                    )

            except:
                print("You didn't provide a valid Employee ID !")

    return Employee_ID


 Stored_value = valid_ID()

 print("Stored value:", Stored_value)


 def valid_name():
    print("\n    2. Employee Name ")

    Employee_name_valid = False

    allowed_name_characters = (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ '-"
    )

    while not Employee_name_valid:
        Employee_Name = input("Enter Employee Name : ")

        if Employee_Name:
            Employee_name_valid = True

            for letter in Employee_Name:
                if not (
                    (letter.isalpha() and (letter.upper() or letter.lower()))
                    and ("a" <= letter <= "z" or "A" <= letter <= "Z")
                ) and (letter not in allowed_name_characters):
                    Employee_name_valid = False

            if Employee_name_valid:
                print("Your Employee Name is: " + Employee_Name)
            else:
                print(
                    "You entered an invalid Employee Name! Please try again: "
                )

        else:
            print("Employee Name is invalid! Please try again: ")

    return Employee_Name

 Stored_name = valid_name()

 print("Stored value:", Stored_name)





 def valid_email():

    print("\n    3. Employee Email Address ")

    Employee_email_valid = False

    forbidden_email_characters = "!\"'#$%^&*()=+,<>/?;:[]{}\\"

    Valid_symbol = "@._-"

    while not Employee_email_valid:
        Employee_Email = input("Enter Employee Email Address : ")

        if Employee_Email:
            Employee_email_valid = True

            for letter in Employee_Email:
                if not (
                    (letter.isalnum() and (letter.upper() or letter.lower()))
                    or letter in Valid_symbol
                ) or (letter in forbidden_email_characters):
                    Employee_email_valid = False

            if Employee_email_valid:
                print("Your Employee Email Address is: " + Employee_Email)
            else:
                print(
                    "You entered an invalid Employee Email Address! Please try again: "
                )

        else:
            print("Employee Email Address is invalid! Please try again: ")

    return Employee_Email

 Stored_email = valid_email()

 print("Stored value:", Stored_email)


 def valid_address():

    print("\n    4. Employee Employee Address ")

    Employee_address_valid = False

    forbidden_address_characters = "!\"'@$%^&*_=+<>?;:[]{}"

    Valid_symbol = " .,-/#"

    while not Employee_address_valid:
        Employee_Address = input("Enter Employee Address : ")

        if Employee_Address:
            Employee_address_valid = True

            for letter in Employee_Address:
                if not (
                    (letter.isalnum() and (letter.upper() or letter.lower()))
                    or letter in Valid_symbol
                ) or (letter in forbidden_address_characters):
                    Employee_address_valid = False

            if Employee_address_valid:
                print("Your Employee Address is: " + Employee_Address)
            else:
                print(
                    "You entered an invalid Employee Address! Please try again: "
                )

        else:
            print("Employee Address is invalid! Please try again: ")

    return Employee_Address

 Stored_address =valid_address()

 print("Stored value:", Stored_address)



 def valid_salary():
    
    print("\n    5. Employee Employee Salary ")

    Employee_salary_valid = False

    while not Employee_salary_valid:
        Employee_Salary = input(" Enter Employee Salary : ")

        if Employee_Salary:
            try:
                Employee_Salary = float(Employee_Salary)

                if 18 <= Employee_Salary <= 27:
                    print("Your Employee Salary is: " + str(Employee_Salary))

                    Employee_salary_valid = True

                else:
                    print(
                        "You entered an invalid Employee Salary! Please try again: "
                    )

            except:
                print("You didn't provide a valid Employee Salary!")

        else:
            print("Employee Salary is invalid! Please try again: ")

    return Employee_Salary
 
 Stored_salary =valid_salary()
 
 print("Stored value:", Stored_salary)


 return {
                 "Employee ID": Stored_value,
                 "Employee Name": Stored_name,
                 "Employee Email": Stored_email,
                 "Employee Address": Stored_address,
                 "Employee Salary": Stored_salary,}
 
def employee_records(employees_list):

 employees_list = {"Employee ID": Employee_ID,"Employee Name": Employee_Name,"Employee Email": Employee_Email,"Employee Address": Employee_Address,"Employee Salary":Employee_Salary}

 employees.append(employee_records)


 
def add_another_employee(): 


  print("\n    7. Ask user to continue or stop ")


  add_another_employee = False


  while not add_another_employee:

        add_another = input("Do you want to enter another employee? (yes/no) : ")

        if add_another == "yes" :

            add_another_employee = True

            

        elif add_another == "no":

            add_another_employee = True


        else:

          print("Invalid input! Please enter yes or no: ")

          return add_another_employee 

def modify_employees(employees_list): 

    print("\n    7. modifications  ")
    
updated_employees = [{"Employee ID": employee_records["Employee ID"],"Employee Name": employee_records["Employee Name"] + " IT Department","Employee Email": employee_records["Employee Email"],"Employee Address": employee_records["Employee Address"],"Employee Salary": round(employee_records["Employee Salary"] * 0.3)}]
    
for employee_records in employees:

 print (employee_records)

 def json_file_name(employees):
     
  json_file_name = "employees_list.json"

 from employees import json_file_name

 print(json_file_name)
        

  
            
Stored_value_1 = employees()

print("Stored value:", Stored_value_1)



 





 







 
 

 






 








