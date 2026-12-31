class Students:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("Average marks of",self.name, "is: ",sum/3)  
s1 = Students("Komal",[99,98,97])
s1.get_avg()