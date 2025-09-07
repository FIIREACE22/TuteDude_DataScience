
def add_employee():
    while True:
        emp_id = int(input("Enter Employee Id==> "))
        
        Name = input("Enter Employee Name==> ")
        Age = int(input("Enter Employee Age==> "))
        Department = input("Enter Employee Department==> ")
        Salary = int(input("Enter Employee Salary==> ")) 
        if emp_id not in Employee_data:
            
            Employee_data[emp_id] = {'Name': Name, 'Age': Age, 'Department': Department , 'Salary': Salary}
            print("Employee Is Added....")
            break
        else:
            continue
            
def view_all_employee():
    
    if not bool(Employee_data):
        print("No Employee Available.....")
    else:
        print("{:<10} {:<10} {:<10} {:<10} {:<10}".format('ID', 'NAME', 'AGE', 'DEPARTMENT', 'SALARY'))
    
        for key,value in Employee_data.items():
        #for key1 , value1 in value.item():
            print("{:<10} {:<10} {:<10} {:<10} {:<10}".format(key ,value['Name'] , value['Age'], value['Department'], value['Salary']))


def search_employee():
    id = int(input("Enter Employee Id to Search Employee==> "))
    if id in Employee_data:
        value = Employee_data[id]
        print("Name = {:>10} \nAge = {:>10} \nDepartment = {:>10} \nSalary = {:>10} ".format(value['Name'] , value['Age'], value['Department'], value['Salary']))
    else :
        print("Employee Not Found...")
    
def main_menu():
    while True:
        print("\n Main menu")
        print("\n 1. Add Employee \n 2. View All Employee \n 3. Search For employee \n 4. Exit")
        n = int(input("\n Enter your choice ==> "))
        match n:
            case 1: add_employee()
            case 2: view_all_employee() 
            case 3: search_employee()
            case 4: break
            case _: print("\n Invalid choice")

if __name__ == "__main__":
    Employee_data = { 101 : {'Name': 'John', 'Age': 28, 'Department': 'HR' , 'Salary': 50000}}
    print("Welcome to Employee Management System")
    main_menu()