class Animal:
    def sound(self):
        print("Animals make sounds.")
class Dog(Animal):
    def sound(self,name):
        super().sound()
        print("dog says: Woof! Woof!",name)
class Cat(Animal):
    def sound(self,name):
        super().sound()
        print("cat says: Meow! Meow!",name)

dog=Dog()
dog.sound("Tommy")
cat=Cat()
cat.sound("jake")


