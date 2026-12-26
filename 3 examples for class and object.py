#1
class student:

    def studentdetails(self):
        self.rollno = int(input("Enter roll number: "))
        self.name = input("Enter name: ")
        self.mark = int(input("Enter mark: "))

    def displaydetails(self):
        print("Roll number:", self.rollno)
        print("Name:", self.name)
        print("Mark:", self.mark)


s1 = student()
s2 = student()

s1.studentdetails()
s2.studentdetails()

s1.displaydetails()
s2.displaydetails()



#2
class employee:

    def employeedetails(self):
        self.id = int(input("Enter employee id: "))
        self.name = input("Enter employee name: ")
        self.salary = int(input("Enter salary: "))

    def displaydetails(self):
        print("Employee id:", self.id)
        print("Employee name:", self.name)
        print("Salary:", self.salary)


e1 = employee()
e2 = employee()

e1.employeedetails()
e2.employeedetails()

e1.displaydetails()
e2.displaydetails()




#3
class mobile:

    def mobiledetails(self):
        self.brand = input("Enter mobile brand: ")
        self.model = input("Enter mobile model: ")
        self.price = int(input("Enter mobile price: "))

    def displaydetails(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)


m1 = mobile()
m2 = mobile()

m1.mobiledetails()
m2.mobiledetails()

m1.displaydetails()
m2.displaydetails()


