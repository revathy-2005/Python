class Rectangle:
    def __init__ (self,length,breadth):
        self.l=length
        self.b=breadth
    def area(self):
        return self.l*self*b
    def perimeter(self):
        return 2*(self.l+self.b)
l=float(input("Enter length 1:"))
b=float(input("Enter breadth 1:"))
s1=Rectangle(l,b)
l=float(input("Enter length 2:"))
b=float(input("Enter breadth 2:"))
s2=Rectangle(l,b)
print("Area 1:",s1.area())
print("Perimeter 1:",s1.perimeter())
print("Area 2:",s2.area())
print("Perimeter 2:",s2.perimeter())
if s1.area()>s2.area():
    print("s1 has greater area")
elif s1.area()<s2.area():
    print("s2 has greater area")
else:
    print("Both have equal area")

