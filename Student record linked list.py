
class StudentNode:
    def _init_(self, name, admission_no, grades):
        self.data={
            'name':name,
            'admission_no':admission_no,
            'grades':grades,}
        self.next= None

class StudentLinkedList:
    def init(self):
        self.head= None

def add_student(self,name,admission_no,grades):
    new_node= StudentNode(name,admission_no,grades)
    if self.head is None:
        self.head=new_node
    else:
        current=self.head
        while current.next:
            current=current.next
            current.next=new_node

def display(self):
    current=self.head
    while current:
        print(f"Name: {current.name}, Admission Number: {current.admission_no}, Grades: {current.grades}")
        current=current.next

def search(self, admission_no):
    current=self.head
    while current:
        if current.admission_no == admission_no:
            return current
        current=current.next
        return None

def delete(self, admission_no):
    if self.head is None:
        return

    if self.head.admission_no == admission_no:
        self.head=self.head.next
        return

    current=self.head
    while current.next:
        if current.next.admission_no == admission_no:
            current.next=current.next.next
            return
        current=current.next

students = StudentLinkedList()
students.add("John", "ADM001", [80, 70, 90])
students.insert_students("Jane", "ADM002", [90, 85, 95])
students.display_students()
print("Search result:", students.search("ADM001").name)
students.delete("A001")
students.display()



