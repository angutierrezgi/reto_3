class MenuItem:
    def __init__(self, name: str, price: float = 0):
        self.name = name
        self.price = price
    def set_price(self, new_price: float):
        if new_price >= 0:
            self.price = new_price
        else:
            print("Invalid price. Must be greater or equal to 0")
    def calculate_total() ->float:
        raise NotImplementedError("Must be implemented by subclasses!")
    
class MainCourse(MenuItem):
    def __init__(self, name: str, price: float, description: str, side_dish: str = None):
        super().__init__(name, price)
        self.description = description
        self.side_dish = side_dish
    def calculate_total(self) -> float:
        if self.side_dish:
            return round(self.price + 3,3)
        else:
            return self.price
    def __str__(self):
        return f"{self.name}, Side dish: {self.side_dish} --- ${self.calculate_total()}\n{self.description}"
    
class Beverage(MenuItem):
    def __init__(self, name: str, price: float, size: int):
        super().__init__(name, price)
        self.size = size
    def calculate_total() -> float:
        raise NotImplementedError("Must be implemented by subclasses!")

class SoftDrink(Beverage):
    def __init__(self, name: str, price: float, size: str):
        super().__init__(name, price, size)
    def calculate_total(self) -> float:
        return self.price
    def __str__(self):
        return f"{self.name} --- ${self.calculate_total()}"

class HouseDrink(Beverage):
    def __init__(self, name: str, price: float, size: str, description: str):
        super().__init__(name, price, size)
        self.description = description
    def calculate_total(self) -> float:
        if self.size >= 1500:
            return self.price + 2
        else:
            return self.price
    def __str__(self):
        return f"{self.name} --- ${self.calculate_total()}\n{self.description}"

class Appetizer(MenuItem):
    def __init__(self, name: str, price: float):
        super().__init__(name, price)
    def calculate_total(self) -> float:
        return self.price
    def __str__(self):
        return f"{self.name} --- ${self.calculate_total()}"
    
class Dessert(MenuItem):
    def __init__(self, name: str, price: float, description: str):
        super().__init__(name, price)
        self.description = description
    def calculate_total(self) -> float:
        return self.price
    def __str__(self):
        return f"{self.name} --- ${self.calculate_total()}\n{self.description}"
        
class Order():
    def __init__(self):
        self.items: list = []
    def add_item(self, item: MenuItem):
        self.items.append(item)
    def calculate_total_bill(self) -> float:
        bill: float = 0
        for item in self.items:
            bill += item.calculate_total()
        return bill
    def __str__(self):
        result: str = "----Bill----\n"
        for item in self.items:
            result += f"{item.name} ${item.calculate_total()}\n"
        result += f"Total: ${round(self.calculate_total_bill(),3)}"
        return result
    
if __name__ == "__main__":
        
    # Menu
    stk_fries = MainCourse("Steak",29.99,"300 gr of Ribeye, resting on a bed of mashed potatoes","Fries")
    stk_alone = MainCourse("Steak",29.99,"300 gr of Ribeye, resting on a bed of mashed potatoes")
    rib_salad = MainCourse("Pork Ribs",24.99,"250 gr of Ribs, accompanied with the 'House Sauce'","Salad")
    coke = SoftDrink("Coca-Cola",4.99,300)
    sprite = SoftDrink("Sprite",3.99,300)
    tea_pers = HouseDrink("Iced Tea",3.99,250,"Freshly prepared Iced Tea, with lemons")
    tea_jar = HouseDrink("Iced Tea",3.99,1500,"A Jar of our freshly prepared Iced Tea, with lemons")
    msc_mul = HouseDrink("Moscow Mule",8.99,300,"Iconic cocktail prepared in the House Bar")
    mozz_stix = Appetizer("Mozzarella Sticks", 8.49)
    onio_rinx = Appetizer("Crunchy Onion Rings", 7.49)
    tiramisu = Dessert("Tiramisu",6.99,"Sweet dessert for those who love coffe")
    red_velv = Dessert("Red Velvet Slice",6.99,"Velvety Vanilla cake for those with a sweet tooth")

    order_obj = Order()

    order_obj.add_item(stk_fries)
    order_obj.add_item(rib_salad)
    order_obj.add_item(mozz_stix)
    order_obj.add_item(tea_jar)
    order_obj.add_item(tiramisu)

    print(order_obj)