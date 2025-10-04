
from smartphone import Smartphone, Smartwatch
from transport import Car, Plane, Boat

def smartphone_demo():
    print("=== Smartphone Demo ===")
    phone = Smartphone("Samsung", "Galaxy S22", 128)
    watch = Smartwatch("Apple", "Watch Series 8", 32, "Black")

    phone.power_on()
    print(phone.get_info())

    print(watch.get_info())
    watch.power_off()
    print(f"Strap color: {watch.get_strap_color()}")
    print()


def transport_demo():
    print("=== Vehicle Polymorphism Demo ===")
    vehicles = [Car(), Plane(), Boat()]
    
    for v in vehicles:
        v.move()


if __name__ == "__main__":
    smartphone_demo()
    transport_demo()
