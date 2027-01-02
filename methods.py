class Laptop:
    storage_type="SSD" # Class property/attribute

    def __init__(self,RAM,storage): # Constructor method
        self.RAM=RAM # Instance property/attribute
        self.storage=storage # Instance property/attribute

    def get_info(self): # Instance method
        print(f"Laptop with {self.RAM} RAM and {self.storage} storage with {Laptop.storage_type} storage type.")


l1=Laptop("16GB","1TB")
l2=Laptop("8GB","512GB")   

l1.get_info() # Calling instance method using instance l1
l2.get_info() # Calling instance method using instance l2