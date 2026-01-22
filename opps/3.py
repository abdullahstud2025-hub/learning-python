# Create a base class Animal with a method sound() that prints "Some sound" .
# Create a derived class Dog that overrides sound() to print "Bark!" .
# Create an object of Dog and call sound() 

class Animal:
    
    def sound(self):
        print("some sounds")
    
class dog(Animal):
        def sound(self):
            # super().sound()
            print("dog barks!")


d = dog()
d.sound()