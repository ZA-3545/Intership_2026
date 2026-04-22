import json
import logging
from datetime import datetime 
class student:
    name:str
    age:int
    def __init__(self,name:str,age:str):
        self.name=name
        self.age=age


class person(student):
    roll_no:int
    marks:float


    def __init__(self,name:str,age:int,roll_no:int,marks:float):
        super().__init__(name,age)
        self.roll_no=roll_no
        self.marks=marks
    
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Roll no : {self.roll_no}")
        print(f"Marks: {self.marks}")
    
        
S1=person("ALI",20,1,78.9)

print(S1.display_info())

list_of_Student=[]
def add_students() :
    for i in range(2):
        student_name=input(f"enter student name: ")
        student_age=input(f"enter student age: ")
        student_roll_no=input(f"enter student roll_no: ")
        student_marks=input(f"enter student marks: ")
        student_detail= {"name":student_name, "age": student_age, "roll_no": student_roll_no, "marks": student_marks}
        list_of_Student.append(student_detail)
        logging.info("student detail added ")
context=list_of_Student
print(add_students())


def create_file(data:str):
    try:
       filename="student_data.txt"
       with open(filename,"w") as f:
            json.dump(data, f, indent=5)
            logging.info("file create successfully ")
    except Exception as e:
        logging.error("detail not found {e}")

print(create_file(context))

def search_student( id:str,filename="student_data.txt"):
    try:
        with open (filename, "r") as f:
            data=json.load(f)
            for item in data:
                if item["roll_no"]==id:
                    return item
                    logging.info("student find  ")
    except Exception as e:
        logging.error("detail not found {e}")

find=search_student(1)
print(find)

def delete_student(id: str, filename="student_data.txt"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
        new_data = []
        found = False

        for item in data:
            if item["roll_no"] != id:
                new_data.append(item)
            else:
                found = True
                logging.error("detail not found {e}")

        with open(filename, "w") as f:
            json.dump(new_data, f, indent=4)

        if found:
            logging.info("student delete successfully ")
        else:
            logging.warning("student not found")

    except Exception as e:
        logging.error("detail not found {e}")


delete_student("2")

def update_detail(id:str, filename="student_data.txt"):
    try:
        with open(filename,"r") as f:
            data=json.load(f)
        new_data=[]
        found=False
        for item in data:
            if item["roll_no"]!=id:
                new_data.append(item)
            else:
                found=True
        if found:
            student_name=input(f"enter student name: ")
            student_age=input(f"enter student age: ")
            student_roll_no=input(f"enter student roll_no: ")
            student_marks=input(f"enter student marks: ")
            student_detail= {"name":student_name, "age": student_age, "roll_no": student_roll_no, "marks": student_marks}
            new_data.append(student_detail)
            logging.info("student detail updated ")

        with open(filename, "w") as f:
            json.dump(new_data, f, indent=4)

    except Exception as e:
        logging.error("detail not found {e}")
update_stu=update_detail("4")
print(update_stu)

logging.basicConfig(
    filename="debugging_file",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.DEBUG  
)



