class Pgo3:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def display(self):
        print(self.name, self.roll)


obj = Pgo3("Jai", 101)
obj.display()  
obj2 = Pgo3("Irsath", 102)
obj3 = Pgo3("Guru",103)
obj2.display()
obj3.display()