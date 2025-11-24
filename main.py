# class Person:
#     def __init__(self, name, phone, age):
#         self.name = name
#         self.phone = phone
#         self.age = age
# from click import group
#     def show(self):
#         print(f"name: {self.name}, phone: {self.phone}")
#
# class Student(Person):
#     def __init__(self,name, phone, age, student):
#         super().__init__(name, phone,age)
#         self.student = student
#
#
#     def show(self):
#         print(f"name: {self.name}, phone: {self.phone}, student: {self.student}")
#
#
# p1 = Person("mame", 465, 15)
# s1 = Student("kfkjldf;", 6544, 554,"kfdbvnfk")




import re
from re import fullmatch


class Student:
    def __init__(self, name, phone, age,email):
        self.name = name
        self.phone = phone
        self.age = age
        self.email = email

class Group:
    def __init__(self, title, profession):
        self.title = title
        self.profession = profession
        self.students = []


    def add_studend(self):
        name = input("name: ")
        if not re.fullmatch(r"[A-Za-z]+", name):
            print("Ism Noto'g'ri")
            return
        phone = input("phone: ")
        if not re.fullmatch(r"\+998[0-9]{9}", phone):
            print("Telefon Raqam Noto'g'ri")
            return
        age = input("age: ")
        if not re.fullmatch(r"[0-9]+", age):
            print("Age Noto'g'ri")
            return
        email = input("email: ")
        if not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email):
            print("Email Noto'g'ri")
            return
        student = Student(name,phone,age,email)
        self.students.append(student)
    def view_student(self):
        if not self.students:
            print("Hozircha Malumot Yo'q ")
        count = 0
        for item in self.students:
            count+=1
            print(f"{count}, name: {item.name}, age: {item.age}")

class OTM:
    def __init__(self, title):
        self.title = title
        self.groups = []


    def add_group(self):
        title = input("title: ")
        if not re.fullmatch(r"[A-Za-z]+", title):
            print("Name Noto'g'ri")
            return
        profession = input("profession: ")
        if not re.fullmatch(r"[A-Za-z]+", profession):
            print("Name Noto'g'ri")
            return
        group = Group(title,profession)
        self.groups.append(group)


    def view_group(self):
        if not self.groups:
            print("Hozircha Malumot Yo'q ")
        count = 0
        for item in self.groups:
            count += 1
            print(f"{count}, name: {item.title}, profession: {item.profession}")


class ERP:
    def __init__(self):
        self.title = "ERP"
        self.otms = []


    def add_otm(self):
        title = input("title: ")
        if not re.fullmatch(r"[A-Za-z]+", title):
            print("Name Noto'g'ri")
            return erp_manager(erp)
        otm = OTM(title)
        self.otms.append(otm)


    def view_otm(self):
        if not self.otms:
            print("Hozircha Malumot Yo'q ")

        count = 0
        for item in self.otms:
            count += 1
            print(f"{count}, name: {item.title}")


erp = ERP()
def group_manager(group: Group):
    while True:
        kod = input('1. add student\n2. view student\n3. one student \n4. break : ')
        if kod == '1':
            print("=============")
            group.add_studend()
            print("-------------")
        elif kod == '2':
            print("=============")
            group.view_student()
            print("-------------")
        elif kod == "3":
            print("=============")
            if len(group.students) == 0:
                print("Group mavjud emas!")
                continue
            group.view_student()
            index = int(input("student_id: "))
            if 1 <= index <= len(group.students):
                student = group.students[index-1]
                print(f" Name: {student.name}, \n Phone: {student.phone},\n Age: {student.age}, \n Email: {student.email}")
            else:
                print("Id Noto'g'ri")
            print("-------------")
        elif kod == "4":
            break
        else:
            print("Faqat (1-4) ni Tanlang")
            break


def otm_manager(otm: OTM):
    while True:
        kod = input('1. add group\n2. view groups\n3. group detail\n4. break: ')
        if kod == '1':
            print("==============")
            otm.add_group()
            print("--------------")
        elif kod == '2':
            print("==============")
            otm.view_group()
            print("--------------")
        elif kod == '3':
            if len(otm.groups) == 0:
                print("Group mavjud emas!")
                continue
            otm.view_group()
            index = int(input("group_id: "))
            group = otm.groups[index-1]
            group_manager(group)
        elif kod == "4":
            break
        else:
            print("Faqat (1-4) ni Tanlang")
            break

def erp_manager(ep: ERP):
    while True:
        kod = input("1. add otm\n2. view otms\n3. OTM detail\n4. break: ")
        if kod == '1':
            print("==============")
            ep.add_otm()
            print("--------------")
        elif kod == '2':
            print("==============")
            ep.view_otm()
            print("--------------")
        elif kod == '3':
            print("==============")
            if len(ep.otms) == 0:
                print("Group mavjud emas!")
                continue
            ep.view_otm()
            print("--------------")
            index = int(input("otm_id: "))
            otm = ep.otms[index-1]
            otm_manager(otm)
        elif kod == "4":
            break
        else:
            print("Faqat (1-4) ni Tanlang")
            break

erp_manager(erp)