

print("\n      Employee information exported from an Excel spreadsheet")

employees = [
    [1121, "Jackie Grainger", 22.22,"NA" ],
    [1122, "Jignesh Thrakkar", 25.25,"NA"],
    [1127, "Dion Green", 28.75, False],
    [1132, "Jacob Gerber", 24.32, True],
    [1137, "Sarah Sanderson", 23.45,"NA"],
    [1138, "Brandon Heck", 25.84, True],
    [1152, "David Toma", 22.65, "NA"],
    [1157, "Charles King", 23.75, False],
    [1121, "Jackie Grainger", 22.22, False],  
    [1152, "David Toma", 22.65,"NA"]         
]

print(employees)


cleaned_database= []

valid_ids = []

for row in employees:
    employee_id = row[0]
    name = row[1]
    wage = row[2]
    Extra= row[3]


    if employee_id not in valid_ids:
                valid_ids.append(employee_id)
        
               
                employee_dict = {
                    "employee_id": employee_id,
                    "employee_name": name,
                    "hourly_wage": wage,
                    "Extra": Extra,
                    
                }
                cleaned_database.append(employee_dict)

print("  1. CLEANED DATABASE ")
for employee_dict1 in cleaned_database:
    print(employee_dict1)
    


print("\n      total_hourly_rate")

cleaned_database= []

valid_ids = []

underpaid_salaries=[]

company_raises = []

for row in employees:
    employee_id = row[0]
    name = row[1]
    wage = row[2]
    Extra= row[3]


    if employee_id not in valid_ids:
            valid_ids.append(employee_id)
    
            
            total_rate = wage * 1.3
    
            
            employee_dict = {
                
                "total_hourly_rate": total_rate
            }
            cleaned_database.append(employee_dict)

            for  employee_dict in cleaned_database:
                   
                             if type( employee_dict) is float:
                              hourly_wage = row[2]
                            
                             
                            
                             print(employee_dict)

                
              
              # the total salary is between 28.15 and 30.65             

            if total_rate >= 28.15 and total_rate <= 30.65:
                            underpaid_salaries.append(employee_dict)
                
                        
            if wage >= 22 and wage < 24:
                            calculated_raise = wage * 0.05
            elif wage >= 24 and wage < 26:
                            calculated_raise = wage * 0.04
            elif wage >= 26 and wage < 28:
                            calculated_raise = wage * 0.03
            else:
                            calculated_raise = wage * 0.02
                
                        
            raise_dict = {
                            "employee_name": name,
                            "calculated_raise": calculated_raise
                        }
            company_raises.append(raise_dict)             




print("\n    2. UNDERPAID SALARIES ")
for employee_dict2 in underpaid_salaries:
    print(employee_dict2)

print("\n   3. COMPANY RAISES ")
for employee_dict3 in company_raises:
    print(employee_dict3)

                            










     


               

    









