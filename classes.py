class Fruit:
    def __init__(self,taste,shape,colour,size,preferance):
        self.__p = preferance
        self.t = taste
        self.s = shape
        self.c = colour
        self.si = size
    def display(self):
        print(self.t,self.s,self.c,self.si,self.__p)
        print("hello")
    def changeshape(self):
        s = input("enter the shape of the fruit: ")
        self.s = s
    def changeshape2(self,sh):
        self.s = sh
    def increase_p(self):
        self.__p = self.__p-1
apple = Fruit("sweet","round","red","medium",4)
apple.display()
apple.changeshape()
apple.display()
apple.changeshape2("qdw")
apple.display()
orange = Fruit("sweet","round","orange","medium",2)
orange.display()
orange.increase_p()
orange.display()
print(orange.__p)