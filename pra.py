class Birds:
    def sound(self):
        print("diffrent Birds makes diffrent sounds")
class Parrot(Birds):
    def sound(self,name):
        super().sound()
        print("parrot can say:Hi!",name)

parrot=Parrot()
parrot.sound("Smith")