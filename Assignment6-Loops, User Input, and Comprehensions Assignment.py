
employees = []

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
        
        else: print("You entered an invalid Employee ID! Please try again: " )

        
        
    except : 
    
     print("You didn't provide a valid Employee ID !" )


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

            if not ((letter.isalpha() and (letter.upper() or letter.lower())) and ("a" <= letter <= "z" or "A" <= letter <= "Z")) and (letter not in allowed_name_characters):

                Employee_name_valid = False

        if Employee_name_valid:

            print("Your Employee Name is: " + Employee_Name)

        else:

            print("You entered an invalid Employee Name! Please try again: ")

            Employee_name_valid = True

    else:

     print("Employee Name is invalid! Please try again: ")



print("\n    3. Employee Email Address ")


Employee_email_valid = False

forbidden_email_characters = "!\"'#$%^&*()=+,<>/?;:[]{}\\"

Valid_symbol = "@._-"

while not Employee_email_valid:

    Employee_Email = input("Enter Employee Email Address : ")

    if Employee_Email:

        Employee_email_valid = True

        for letter in Employee_Email:

            if not ((letter.isalnum() and (letter.upper() or letter.lower())) or letter in Valid_symbol) or (letter in forbidden_email_characters):

                Employee_email_valid = False

        if Employee_email_valid:

            print("Your Employee Email Address is: " + Employee_Email)

        else:

            print(
                "You entered an invalid Employee Email Address! Please try again: "
            )

    else:

        print("Employee Email Address is invalid! Please try again: ")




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
            Employee_address_valid = True

    else:

        print("Employee Address is invalid! Please try again: ")
        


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





print("\n    6. The complete list of employee records ")

employee_records = {"Employee ID": Employee_ID,"Employee Name": Employee_Name,"Employee Email": Employee_Email,"Employee Address": Employee_Address,"Employee Salary":Employee_Salary}

employees.append(employee_records)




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



print("\n    7. modifications  ")



updated_employees = [{"Employee ID": employee_records["Employee ID"],"Employee Name": employee_records["Employee Name"] + " IT Department","Employee Email": employee_records["Employee Email"],"Employee Address": employee_records["Employee Address"],"Employee Salary": round(employee_records["Employee Salary"] * 0.3)}]
    
for employee_records in employees:

 print (employee_records)










