employees = {}

while True:
    print("\n1.Add Employee")
    print("2.View Employees")
    print("3.Search Employee")
    print("4.Delete Employee")
    print("5.Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        emp_id = input("Enter ID: ")
        name = input("Enter Name: ")
        dept = input("Enter Department: ")

        employees[emp_id] = {
            "Name": name,
            "Department": dept
        }

        print("Employee Added Successfully!")

    elif choice == '2':
        for emp_id, details in employees.items():
            print(emp_id, details)

    elif choice == '3':
        emp_id = input("Enter ID to Search: ")

        if emp_id in employees:
            print(employees[emp_id])
        else:
            print("Employee Not Found")

    elif choice == '4':
        emp_id = input("Enter ID to Delete: ")

        if emp_id in employees:
            del employees[emp_id]
            print("Deleted Successfully")
        else:
            print("Employee Not Found")

    elif choice == '5':
        break

    else:
        print("Invalid Choice")