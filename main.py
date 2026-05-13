class Home:
    kocha = "Al-Xorazmiy"
    def __init__(self, maydon, qavat, uy_raqami):
        self.maydon = maydon
        self.qavat = qavat
        self.uy_raqami = uy_raqami

uy1 = Home(60, 1, 2)
uy2 = Home(70, 2, 7)
print(uy1.kocha)
print(uy2.kocha)

uy1.kocha = "Al-Beruniy"
print(uy1.kocha)
print(uy2.kocha)

Home.kocha = "Obod"
print(uy1.kocha)
print(uy2.kocha)

# 1
class Student:
    country = "Uzbekistan"

    def __init__(self, fullname, age, course, grade):
        self.fullname = fullname
        self.age = age
        self.course = course
        self.grade = grade

    def show_info(self):
        print(f"Ism: {self.fullname}")
        print(f"Yosh: {self.age}")
        print(f"Kurs: {self.course}")
        print(f"Bahosi: {self.grade}")
        print(f"Mamlakat: {Student.country}")

    def change_grade(self, new_grade):
        print(f"{self.fullname} bahosi o'zgardi: {self.grade} -> {new_grade}")
        self.grade = new_grade

s1 = Student("Azamat", 21, "Backend", "B")
s2 = Student("Ali", 19, "Frontend", "C")
s3 = Student("Vali", 22, "Design", "A")

s1.show_info()
print("------------")
s2.show_info()
print("------------")
s3.show_info()

print("\n===== O'ZGARISHDAN KEYIN =====\n")

s1.change_grade("A")
s2.change_grade("B+")

print("\n--- YANGILANGAN MA'LUMOTLAR ---\n")
s1.show_info()
print("------------")
s2.show_info()


# 6-m
class Book:
    library_name = "Central Library"
    language = "English"

    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price

    def show_book(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Pages: {self.pages}")
        print(f"Price: {self.price}")

    def change_price(self, new_price):
        self.price = new_price

    def add_pages(self, count):
        self.pages += count
book1 = Book("O'tkan kunlar", "Abdulla Qodiriy", 250, 50000)

book1.show_book()

print("\n--- O'zgartirish ---")
book1.change_price(60000)
book1.add_pages(30)

book1.show_book()


# 7-m
class BankCard:
    bank_name = "Anor Bank"
    currency = "UZS"

    def __init__(self,owner, balance, card_number, password):
        self.owner = owner
        self.balance = balance
        self.card_number = card_number
        self.password = password

    def show_card(self):
        print(f"Mulk egasi: {self.owner}")
        print(f"Pul miqdori {self.balance}")
        print(f"Karta raqam {self.card_number}")
        print(f"Parol {self.password}")



# 1-m
class Student:
    def __init__(self, fullname, grade):
        self.fullname = fullname
        self.__grade = grade

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        self.__grade = new_grade


s1 = Student('Ali Valiyev', 4)

print(s1.fullname)

grade = s1.get_grade()
print(grade)

s1.set_grade(5)
print(s1.get_grade())

# 2-m
class Car:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        self.__price = new_price

c1 = Car("BMW", 45000)
print(c1.name)
print(c1.get_price())

c1.set_price(50000)
print(c1.get_price())

# 3-m
class Phone:
    def __init__(self,model, battary):
        self.model = model
        self.__battary = battary

    def get_battary(self):
        return self.__battary

    def set_battary(self, new_battary):
        self.__battary = new_battary

p1 = Phone('iPhone 15', 90)
print(p1.model)
print(p1.get_battary())

p1.set_battary(100)
print(p1.get_battary())

# 4-m
class Teacher:
    def __init__(self,fullname, salary):
        self.fullname = fullname
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        self.__salary = new_salary

t1 = Teacher('Karimov Aziz', 500)
print(t1.fullname)
print(t1.get_salary())

t1.set_salary(700)
print(t1.get_salary())

# 5-m
class Laptop:
    def __init__(self, brand, ram):
        self.brand = brand
        self.__ram = ram

    def get_ram(self):
        return self.__ram

    def set_ram(self,new_ram):
        self.__ram = new_ram

l1 = Laptop('HP', 8)
print(l1.brand)
print(l1.get_ram())

l1.set_ram(16)
print(l1.get_ram())

# 6-m
class User:
    def __init__(self,username, password):
        self.username = username
        self.__password = password

    def get_password(self):
        return self.__password

    def set_password(self, new_password):
        self.__password = new_password

u1 = User('admin', 12345)
print(u1.username)
print(u1.get_password())

u1.set_password(54321)
print(u1.get_password())

# 7-m
class University:
    def __init__(self,name, students_count):
        self.name = name
        self.__students_count = students_count

    def get_students_count(self):
        return self.__students_count

    def set_students_count(self, new_students_count):
        self.__students_count = new_students_count

u1 = University('TATU', 12000)
print(u1.name)
print(u1.get_students_count())

u1.set_students_count(15000)
print(u1.get_students_count())

# 8-m
class Animal:
    def __init__(self,name,age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        self.__age = new_age

a1 = Animal('Sher', 5)
print(a1.name)
print(a1.get_age())

a1.set_age(6)
print(a1.get_age())

# 9-m
class Game:
    def __init__(self,title,level):
        self.title = title
        self.__level = level

    def get_level(self):
        return self.__level

    def set_level(self, new_level):
        self.__level = new_level

g1 = Game('Minecraft', 10)
print(g1.title)
print(g1.get_level())

g1.set_level(20)
print(g1.get_level())

# 10-m
class Hospital:
    def __init__(self,name,rooms):
        self.name = name
        self.__rooms = rooms

    def get_rooms(self):
        return self.__rooms

    def set_rooms(self, new_rooms):
        self.__rooms = new_rooms

h1 = Hospital('Shifo', 50)
print(h1.name)
print(h1.get_rooms())

h1.set_rooms(70)
print(h1.get_rooms())

# 11-m
class Market:
    def __init__(self,name,income):
        self.name = name
        self.__income = income

    def get_income(self):
        return self.__income

    def set_income(self, new_income):
        self.__income = new_income

m1 = Market('Korzinka', 100000)
print(m1.name)
print(m1.get_income())

m1.set_income(150000)
print(m1.get_income())

# 12-m
class Employee:
    def __init__(self,fullname,experience):
        self.fullname = fullname
        self.__experience = experience

    def get_experience(self):
        return self.__experience

    def set_experience(self, new_experience):
        self.__experience = new_experience

e1 = Employee('Rustam Aliyev', 3)
print(e1.fullname)
print(e1.get_experience())

e1.set_experience(5)
print(e1.get_experience())
