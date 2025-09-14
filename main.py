import random

class Cat:
    def __init__(self, name):
        self.name = name
        self.gladness = 50
        self.hunger = 50
        self.alive = True

    def eat(self):
        print(f"{self.name} їсть 🥘")
        self.hunger += 10
        self.gladness -= 3
        self._limit_stats()

    def sleep(self):
        print(f"{self.name} спить 😴")
        self.gladness += 5
        self.hunger -= 2
        self._limit_stats()

    def play(self):
        print(f"{self.name} грається 🧶")
        self.gladness += 3
        self.hunger -= 5
        self._limit_stats()

    def dirty(self):
        print(f"{self.name} брудний 😣")
        self.gladness += 3
        self.hunger -= 4
        self._limit_stats()

    def mouse(self):
        print(f"{self.name} ловить мишей 🐁")
        self.gladness += 4
        self.hunger -= 4
        self._limit_stats()

    def hide(self):
        print(f"{self.name} ховається від господаря😶‍🌫️")
        self.gladness += 3
        self.hunger += 1
        self._limit_stats()

    def tail_play(self):
        print(f"{self.name} махає хвостиком🐈")
        self.gladness += 3
        self.hunger += 0
        self._limit_stats()

    def run(self):
        print(f"{self.name} втікає від господаря👹")
        self.gladness += 3
        self.hunger += 1
        self._limit_stats()

    def _limit_stats(self):
        if self.hunger > 100:
            self.hunger = 100
        elif self.hunger < 0:
            self.hunger = 0

        if self.gladness > 100:
            self.gladness = 100
        elif self.gladness < 0:
            self.gladness = 0

    def is_alive(self):
        if self.hunger >= 100:
            print(f"{self.name} дуже голодний! 😿")
            self.alive = False
        elif self.gladness <= 0:
            print(f"{self.name} дуже сумний! 😿")
            self.alive = False

    def end_of_day(self):
        print(f"Настрій: {self.gladness}")
        print(f"Голод: {self.hunger}")

    def live(self, day):
        print(f"\n{'='*20} День {day} {'='*20}")
        live_cube = random.randint(1, 8)
        if live_cube == 1:
            self.eat()
        elif live_cube == 2:
            self.sleep()
        elif live_cube == 3:
            self.play()
        elif live_cube == 4:
            self.mouse()
        elif live_cube == 5:
            self.dirty()
        elif live_cube == 6:
            self.hide()
        elif live_cube == 7:
            self.tail_play()
        elif live_cube == 8:
            self.run()

        self.end_of_day()
        self.is_alive()

my_cat = Cat("Пустунчик")

for day in range(1, 366):
    if not my_cat.alive:
        print(f"{my_cat.name} помер...")
        break
    my_cat.live(day)