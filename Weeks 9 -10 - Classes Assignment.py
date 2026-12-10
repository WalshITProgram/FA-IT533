# STEP 1: Create Instructor and Student classes 

class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def displayInformation(self):
        print("Name:", self.name)
        print("Email:", self.email)

class Student(Person):
    def __init__(self, name, email, student_id, program_of_study):
        super().__init__(name, email)
        self.student_id = student_id
        self.program_of_study = program_of_study

    def displayInformation(self):
        super().displayInformation()
        print("Student ID:", self.student_id)
        print("Program of Study:", self.program_of_study)

class Instructor(Person):
    def __init__(self, name, email, instructor_id, last_institution, highest_degree):
        super().__init__(name, email)
        self.instructor_id = instructor_id
        self.last_institution = last_institution
        self.highest_degree = highest_degree

    def displayInformation(self):
        super().displayInformation()
        print("Instructor ID:", self.instructor_id)
        print("Last Institution Graduated From:", self.last_institution)
        print("Highest Degree Earned:", self.highest_degree)

# STEP 2: Validator Class

class Validator:
    # Validate user type (must be "instructor" or "student")
    def validate_user_type(self, user_type):
        return user_type.lower() == "student" or user_type.lower() == "instructor"

    # Validate Student ID (required, numeric, 7 or less digits long)
    def validate_student_id(self, student_id):
        return student_id.isdigit() and 1 <= len(student_id) <= 7

    # Validate Instructor ID (required, numeric, 5 or less digits long)
    def validate_instructor_id(self, instructor_id):
        return instructor_id.isdigit() and 1 <= len(instructor_id) <= 5

    # Validate required text fields (program of study, last institution, highest degree)
    def validate_required(self, value):
        return len(value) > 0

    # Validate Name (required, primarily upper/lower-case letters, no forbidden characters)
    def validate_name(self, name):
        allowed_name_characters = (
            "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ '-"
        )
        if len(name) == 0:
            return False

        for letter in name:
            if not (
                (letter.isalpha() and (letter.upper() or letter.lower()))
                and ("a" <= letter <= "z" or "A" <= letter <= "Z")
            ) and (letter not in allowed_name_characters):
                return False

        return True

    def validate_email(self, email):
        forbidden_email_characters = "!\"'#$%^&*()=+,<>/?;:[]{}\\"
        Valid_symbol = "@._-"
        if len(email) == 0:
            return False

        for letter in email:
            if not (
                (letter.isalnum() and (letter.upper() or letter.lower()))
                or letter in Valid_symbol
            ) or (letter in forbidden_email_characters):
                return False

        return True

# STEP 3: the program asks the user to re-enter it before continuing on

college_records = []
validator = Validator()
keep_going = "yes"

while keep_going.lower() == "yes":

    user_type = input("Enter user type (student or instructor): ")
    while not validator.validate_user_type(user_type):
        print("invalid!: Please enter 'student' or 'instructor'.")
        user_type = input("Enter user type (student or instructor): ")

    user_type = user_type.lower()

    if user_type == "student":
        student_id = input("Enter Student ID (7 or less digits): ")
        while not validator.validate_student_id(student_id):
            print("invalid!: Student ID is required and must be a number with 7 or less digits.")
            student_id = input("Enter Student ID (7 or less digits): ")

        program_of_study = input("Enter program of study: ")
        while not validator.validate_required(program_of_study):
            print("invalid!: Program of study is required.")
            program_of_study = input("Enter program of study: ")

    elif user_type == "instructor":
        instructor_id = input("Enter Instructor ID (5 or less digits): ")
        while not validator.validate_instructor_id(instructor_id):
            print("invalid!: Instructor ID is required and must be a number with 5 or less digits.")
            instructor_id = input("Enter Instructor ID (5 or less digits): ")

        last_institution = input("Enter last institution graduated from: ")
        while not validator.validate_required(last_institution):
            print("invalid!: Last institution is required.")
            last_institution = input("Enter last institution graduated from: ")

        highest_degree = input("Enter highest degree earned: ")
        while not validator.validate_required(highest_degree):
            print("invalid!:Highest degree earned is required.")
            highest_degree = input("Enter highest degree earned: ")

    name = input("Enter name: ")
    while not validator.validate_name(name):
        print("You entered an invalid name! Please try again:")
        name = input("Enter name: ")

    email = input("Enter email address: ")
    while not validator.validate_email(email):
        print("You entered an invalid email address! Please try again:")
        email = input("Enter email address: ")

    if user_type == "student":
        person = Student(name, email, student_id, program_of_study)
    else:
        person = Instructor(name, email, instructor_id, last_institution, highest_degree)

    college_records.append(person)

    keep_going = input("Would you like to enter another individual? (yes/no): ")
    while keep_going.lower() not in ("yes", "no"):
        print("Invalid input! Please enter yes or no:")
        keep_going = input("Would you like to enter another individual? (yes/no): ")

# STEP 4: Output All Collected Records

print("\n--- All College Records ---")
for record in college_records:
    record.displayInformation()
