# reto_3
This repository refers to the activities proposed for class 7 and 8 of the Object Oriented Pogramming course.
___
## Clases de Rectángulo y Línea
Se ha creado la clase *Line*, con atributos de instancia **start**, **end**, **length**, **slope**, tales que nos permitan definir a la Clase *Line* compuesta de instancias de la clase *Point*, y sus métodos para definir los atributos de la primera, así mismo, definimos los métodos ***compute_length***, ***compute_slope***, que nos permiten acceder a los dos últimos atributos, a manera de ***getters***. Siguiente a esto definimos los métodos ***compute_horizontal_cross*** y ***compute_vertical_cross*** que nos permiten concluir si la instancia de la clase *Line* tiene un cruce con el eje ***x*** y ***y*** respectivamente, y finalmente un método ***discretize_line*** que nos permite dividir la instancia en diferentes puntos.

Después de eso, definimos una clase *Rectangle* que consta de 4 métodos de inicialización:
 * Method 1: Bottom-left corner(Point) + width and height.
 * Method 2: Center(Point) + width and height.
 * Method 3: Two opposite corners (Points) e.g. Bottom-left and Upper-right.
 * Method 4: Composition of 4 lines.

```python
class Point:
    definition: str = "Entidad geometrica abstracta que representa una ubicación en un espacio."
    def __init__(self, x: float=0, y: float=0):
        self.x = x
        self.y = y
    def move(self, new_x: float, new_y: float):
        self.x = new_x
        self.y = new_y
    def reset(self):
        self.x = 0
        self.y = 0
    def compute_distance(self, point: "Point")-> float:
        distance = ((self.x - point.x)**2+(self.y - point.y)**2)**(0.5)
        return distance
    def __repr__(self):
        return f"({self.x},{self.y})"
    
class Line:
    def __init__(self, start_point: Point, end_point: Point):
        self.start: Point = start_point
        self.end: Point = end_point
        self.__length: float = start_point.compute_distance(end_point)
        if self.end.x - self.start.x == 0:
            self.__slope = None
        else:
            self.__slope = (self.end.y - self.start.y) / (self.end.x - self.start.x)
    def compute_length(self) -> float:
        return self.__length
    def compute_slope(self) -> float:
        return self.__slope
    def compute_horizontal_cross(self) -> bool:
        x_intersect: bool = False
        if self.start.y >= 0 and self.end.y <= 0:
            x_intersect = True
        elif self.start.y <= 0 and self.end.y >= 0:
            x_intersect = True
        return x_intersect
    def compute_vertical_cross(self) -> bool:
        y_intersect: bool = False
        if self.start.x >= 0 and self.end.x <= 0:
            y_intersect = True
        elif self.start.x <= 0 and self.end.x >= 0:
            y_intersect = True
        return y_intersect
    def discretize_line(self, n : int) -> list:
        i: int = 0
        points: list = []
        while(i < n):
            aux_x = self.start.x + ((i / (n - 1)) * (self.end.x - self.start.x))
            aux_y = self.start.y + ((i / (n - 1)) * (self.end.y - self.start.y))
            points.append(Point(round(aux_x, 3),round(aux_y, 3)))
            i += 1
        return points
    def __str__(self):
        result: list = [
            f"Start: {self.start}",
            f"End: {self.end}",
            f"Length: {self.compute_length()}",
            f"Slope: {self.compute_slope()}",
            f"Cross x-axis: {self.compute_horizontal_cross()}",
            f"Cross y-axis: {self.compute_vertical_cross()}"
        ]
        return "\n".join(result)

    
class Rectangle():
    def __init__(self, method: int, *args):
        match method:
            case 1:
                btm_left, width, height = args
                self.btm_left = btm_left
                self.width = width
                self.height = height
                self.center = Point(self.btm_left.x + width/2, self.btm_left.y + height/2)
            case 2:
                center, width, height = args
                self.center = center
                self.btm_left = Point(self.center.x - width/2, self.center.y - height/2)
                self.width = width
                self. height = height
            case 3:
                pt_1, pt_2 = args
                self.btm_left = pt_1
                self.top_right = pt_2
                self.width = (self.top_right.x - self.btm_left.x)
                self.height = (self.top_right.y - self.btm_left.y)
                self.center = Point(self.btm_left.x + self.width/2, self.btm_left.y + self.height/2)
            case 4:
                l1, l2, l3, l4 = args
                lines = [l1, l2, l3, l4]

                x_coords = [line.start.x for line in lines] + [line.end.x for line in lines]
                y_coords = [line.start.y for line in lines] + [line.end.y for line in lines]

                self.btm_left = Point(min(x_coords),min(y_coords))
                self.width = max(x_coords) - min(x_coords)
                self.height = max(y_coords) - min(y_coords)
                self.center = Point(self.btm_left.x + self.width/2, self.btm_left.y + self.height/2)
    def compute_area(self) -> float:
        return self.width * self.height
    def compute_perimeter(self) -> float:
        return 2*self.width + 2*self.height
    def compute_interference_point(self, point: Point) -> bool:
        x_interference: bool = (self.btm_left.x <= point.x <= (self.btm_left.x + self.width))
        y_interference: bool = (self.btm_left.y <= point.y <= (self.btm_left.y + self.height))
        return x_interference and y_interference
    
class Square(Rectangle):
    def __init__(self, method: int, *args):
        match method:
            case 1:
                btm_left, side_length = args
                super().__init__(1,btm_left,side_length,side_length)
            case 2:
                center, side_length = args
                super().__init__(2,center,side_length,side_length)
            case 3:
                pt_1, pt_2 = args
                super().__init__(3,pt_1,pt_2)
            case 4:
                l1, l2, l3, l4 = args
                super().__init__(4,l1,l2,l3,l4)
        


if __name__ == "__main__":

    # Testing line initialization and methods
    p1 = Point(0, 0)
    p2 = Point(4, 3)
    line = Line(p1, p2)
    print(line)
    print(line.discretize_line(10))

    print("\n-.-.-.-.-.-.-.-.-.-.-.-\n")

    # Rectangle Method 1: Bottom-left + width + height
    rect1 = Rectangle(1, Point(1, 1), 6, 4)
    print("\nRectangle Method 1:", vars(rect1))

    # Rectangle Method 2: Center + width + height
    rect2 = Rectangle(2, Point(4, 3), 6, 4)
    print("Rectangle Method 2:", vars(rect2))

    # Rectangle Method 3: Two opposite corners
    rect3 = Rectangle(3, Point(1, 1), Point(7, 5))
    print("Rectangle Method 3:", vars(rect3))

    # Rectangle Method 4: Four lines
    l1 = Line(Point(1, 1), Point(7, 1))
    l2 = Line(Point(7, 1), Point(7, 5))
    l3 = Line(Point(7, 5), Point(1, 5))
    l4 = Line(Point(1, 5), Point(1, 1))
    rect4 = Rectangle(4, l1, l2, l3, l4)
    print("Rectangle Method 4:", vars(rect4))

    # Test compute_area, compute_perimeter, compute_interference_point
    print("\nArea (rect1):", rect1.compute_area())
    print("Perimeter (rect1):", rect1.compute_perimeter())

    test_point = Point(3, 2)
    print(f"Point{test_point} Inside? : {rect1.compute_interference_point(test_point)}")

    outside_point = Point(10, 10)
    print(f"Point{outside_point} Inside? : {rect1.compute_interference_point(outside_point)}")
```
___

## Escenario de Restaurante
Se creó un escenario de modelado de un restaurante y su servicio de orden. Así, se creó una clase llamada *MenuItem* de la cual heredan todas las demás subclases, la cual consiste de un **name** y **price**, y dos métodos para modificar y obtener el precio, **set_price** y **calculate_total** respectivamente. Además se crearon las subclases *MainCourse*, *Beverage* (de la cual heredan a su vez *SoftDrink* y *HouseDrink*), *Appetizer* y *Dessert*. Así mismo, se creó una clase *Order* que contiene instancias de las demás clases, y calcula el costo final de la cuenta.
### Diagrama UML
```mermaid
classDiagram
    class Order {
	    +list: items[MenuItem: item]
	    +add_item(items[item])
	    +calculate_total_bill() -> float
	    +apply_discount() -> float
    }

    class MenuItem {
	    +str: name
	    -float: price
	    +set_price()
	    +get_price() -> float
    }

    class MainCourse {
	    +str: description
        +str: side_dish
	    +set_price()
	    +get_price() -> float
    }

    class Beverage {
        +int: Size ~ml~
	    +set_price()
	    +get_price() -> float
    }

    class SoftDrink {
	    +set_price()
	    +get_price() -> float
    }

    class HouseDrink {
	    +str: description
	    +set_price()
	    +get_price() -> float
    }

    class Appetizer {
	    +set_price()
	    +get_price() -> float
    }

    class Dessert {
	    +str: description
	    +set_price()
	    +get_price() -> float
    }

    Order *-- MenuItem
    MenuItem <|-- MainCourse
    MenuItem <|-- Beverage
    MenuItem <|-- Appetizer
    MenuItem <|-- Dessert
    Beverage <|-- SoftDrink
    Beverage <|-- HouseDrink
```
### Código
```python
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
```
