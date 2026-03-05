class A:
    def saluer(self): print("Bonjour depuis A")

class B(A):
    def saluer(self): 
        super().saluer()
        print("Bonjour depuis B")

class C(A):
    def saluer(self): 
        super().saluer()
        print("Bonjour depuis C")

class D(B, C):  # hérite de B et C
    def saluer(self): 
        super().saluer()
        print("Bonjour depuis D")

D().saluer()  # qui est appelé ?

# Afficher le MRO
print(D.__mro__)