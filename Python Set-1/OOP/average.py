class student:
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks

    def sum(self):
        total=0
        for val in self.marks:
            total += val
        print(f"The total marks of {self.name} is:",total)
    
    def avg(self):
        total=sum(self.marks)
        avg=total/len(self.marks)
        print(f"The average marks of {self.name} is:",avg)


a=student("Samrat",[80,90,85])
b=student("Samman",[85,90,85,90])

a.sum()
a.avg()
b.sum()
b.avg()