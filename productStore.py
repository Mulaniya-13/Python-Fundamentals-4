class Product:
    count=0 # Class Property/Attribute

    def __init__(self,name,price): 
        self.name=name # Instance Property/Attribute
        self.price=price # Instance Property/Attribute
        Product.count+=1 # Incrementing the class property count by 1 whenever a new instance is created


    def get_info(self): # Instance Method
        print(f"Product Name: {self.name}, Price: {self.price}")

    @classmethod
    def get_count(cls): # Class Method
        print(f"Total number of products created: {cls.count}")  

    @staticmethod
    def calc_discount(price,discount): # Static Method
        discounted_price=price-(price*discount/100)
        print(f"Discounted price is: {discounted_price}")      


p1=Product("Laptop",1000)
p2=Product("Smartphone",500)
p3=Product("Tablet",300)

p1.get_info()
p2.get_info()
p3.get_info()

Product.get_count() # Calling class method using class name, we can also call class method using instance like p1.get_count() or p2.get_count() or p3.get_count()

Product.calc_discount(1000,10) # Calling static method using class name, we can also call static method using instance like p1.calc_discount(1000,10) or p2.calc_discount(1000,10) or p3.calc_discount(1000,10)
p1.calc_discount(p1.price,20) # Calling static method using instance p1