import math


class Shape:
    _counter = 1

    def __init__(self):
        self.id = Shape._counter
        Shape._counter += 1

    def __str__(self):
        raise NotImplementedError


class Point(Shape):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y

    def __str__(self):
        return f"#{self.id} Точка ({self.x}, {self.y})"


class Segment(Shape):
    def __init__(self, x1, y1, x2, y2):
        super().__init__()
        self.x1, self.y1 = x1, y1
        self.x2, self.y2 = x2, y2

    def length(self):
        return math.hypot(self.x2 - self.x1, self.y2 - self.y1)

    def __str__(self):
        return (f"#{self.id} Отрезок "
                f"({self.x1}, {self.y1}) → ({self.x2}, {self.y2}), "
                f"длина={self.length():.2f}")


class Circle(Shape):
    def __init__(self, cx, cy, r):
        super().__init__()
        self.cx, self.cy = cx, cy
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def __str__(self):
        return (f"#{self.id} Круг "
                f"центр=({self.cx}, {self.cy}), радиус={self.r}, "
                f"площадь={self.area():.2f}")


class Square(Shape):
    def __init__(self, x, y, side):
        super().__init__()
        self.x, self.y = x, y
        self.side = side

    def area(self):
        return self.side ** 2

    def __str__(self):
        return (f"#{self.id} Квадрат "
                f"угол=({self.x}, {self.y}), сторона={self.side}, "
                f"площадь={self.area():.2f}")


class Editor:
    def __init__(self):
        self.shapes = {}

    def add(self):
        print("\n  1. Точка")
        print("  2. Отрезок")
        print("  3. Круг")
        print("  4. Квадрат")
        choice = input("Тип фигуры: ").strip()

        try:
            if choice == "1":
                x = float(input("x: "))
                y = float(input("y: "))
                shape = Point(x, y)

            elif choice == "2":
                x1 = float(input("x1: "))
                y1 = float(input("y1: "))
                x2 = float(input("x2: "))
                y2 = float(input("y2: "))
                shape = Segment(x1, y1, x2, y2)

            elif choice == "3":
                cx = float(input("x центра: "))
                cy = float(input("y центра: "))
                r  = float(input("радиус: "))
                shape = Circle(cx, cy, r)

            elif choice == "4":
                x    = float(input("x угла: "))
                y    = float(input("y угла: "))
                side = float(input("сторона: "))
                shape = Square(x, y, side)

            else:
                print("Неверный выбор.")
                return

            self.shapes[shape.id] = shape
            print(f"Добавлено: {shape}")

        except ValueError:
            print("Ошибка: введите числовое значение.")

    def remove(self):
        try:
            num = int(input("Номер фигуры: "))
            if num in self.shapes:
                print(f"Удалено: {self.shapes.pop(num)}")
            else:
                print(f"Фигура #{num} не найдена.")
        except ValueError:
            print("Ошибка: введите номер.")

    def list_shapes(self):
        if not self.shapes:
            print("Список пуст.")
            return
        print(f"\nВсего фигур: {len(self.shapes)}")
        for shape in self.shapes.values():
            print(" ", shape)

    def run(self):
        menu = {
            "1": ("Добавить фигуру", self.add),
            "2": ("Удалить фигуру",  self.remove),
            "3": ("Список фигур",    self.list_shapes),
            "4": ("Выход",           None),
        }

        while True:
            print()
            for key, (label, _) in menu.items():
                print(f"{key}.{label}")
            choice = input("\nДействие: ").strip()

            if choice == "4":
                break
            elif choice in menu:
                menu[choice][1]()
            else:
                print("Неверный ввод.")


if __name__ == "__main__":
    Editor().run()