
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.is_on = False

    def power_on(self):
        self.is_on = True
        print(f"{self.brand} {self.model} is now ON.")

    def power_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is now OFF.")

    def get_info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage."
    

# Subclass with inheritance and encapsulation 
 
class Smartwatch(Smartphone):
    def __init__(self, brand, model, storage, strap_color):
        super().__init__(brand, model, storage)
        self.__strap_color = strap_color  # Private attribute (encapsulation)

    def get_strap_color(self):
        return self.__strap_color

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info} and a {self.__strap_color} strap (Smartwatch)"
