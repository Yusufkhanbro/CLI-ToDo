class ToDo:
    def __init__(self):
        self.works=[]
    def add_work(self,work):
        self.works.append(work)
        print(f"Added:{work}")
    def remove_work(self,work):
        if work in self.works:
            self.works.remove(work)
            print(f"Removed:{work}")
        else:
            print("Error!There's no such work")
    def show_work(self):
        if not self.works:
            print("There's no such work in list.")
        else:
            for x in self.works:
                print(x)
app=ToDo()
while True:
    print("                                         Enter 1 to add")
    print("                                         Enter 2 to remove")
    print("                                         Enter 3 to show works")
    try:
        enter=int(input("Enter:"))
    except ValueError:
        print("Invalid input!Please enter numbers only")
        continue
    if enter==1:
        add=input("Add work: ")
        app.add_work(add)
    elif enter==2:
        remove=input("Removed: ")
        app.remove_work(remove)
    elif enter==3:
        app.show_work()