# class animal:
    
#     def speak(self):
#         print("animals can make sound")
        
        
# class dog(animal):
#     def bark(self):
#         print("dog barks")


# d = dog()
# d.speak()
# d.bark()

class animal:
    
    def speak(self):
        print("animals can make sound")
        
        
class dog(animal):
    def speak(self):
        super().speak()
        print("dog barks")
        
class cat(animal):
    def speak(self):
        print("cat's meow")


d = dog()
d.speak()

c = cat()
c.speak()