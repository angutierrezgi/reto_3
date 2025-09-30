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