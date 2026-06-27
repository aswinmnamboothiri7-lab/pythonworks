class Employee:
    def __init__(self,name,id,department):
        self.name=name
        self.id=id
        self.department=department
class Devoloper(Employee):
    def __init__(self,name,id,department,programming_language,framework):
        super().__init__(name,id,department)
        self.language=programming_language
        self.framework=framework
    def display_developer(self):
        print(self.department,self.framework)
developer_instance=Devoloper("vipin",1,"developer","python","django")
developer_instance.display_developer()
    