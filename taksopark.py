import re

def check_name(name):
    return bool(re.fullmatch(r"[A-Za-zА-Яа-яЁё\s]+", name))

def check_phone(phone):
    return bool(re.fullmatch(r"\d{9,12}", phone))

class User:
    def __init__(self, name, phone, seria, age):
        if not check_name(name):
            raise ValueError("Ism noto‘g‘ri!")
        if not check_phone(phone):
            raise ValueError("Telefon noto‘g‘ri!")

        self.name = name
        self.phone = phone
        self.seria = seria
        self.age = int(age)
        self.password = "0000"
        self.is_admin = False
        self.is_active = True

    def edit(self):
        print("""
1. Name
2. Phone
3. Age
4. Password
        """)
        x = input("Tanlang: ")

        if x == "1":
            new = input("Yangi ism: ")
            if check_name(new):
                self.name = new
            else:
                print("Noto‘g‘ri ism!")
        elif x == "2":
            new = input("Yangi telefon: ")
            if check_phone(new):
                self.phone = new
            else:
                print("Telefon xato!")
        elif x == "3":
            self.age = int(input("Yangi yosh: "))
        elif x == "4":
            self.password = input("Yangi parol: ")
        else:
            print("Noto‘g‘ri tanlov!")

class Car:
    def __init__(self, model, brand, seria, year, price_per_day):
        self.model = model
        self.brand = brand
        self.seria = seria
        self.year = int(year)
        self.price_per_day = int(price_per_day)
        self.is_busy = False
        self.is_active = True

    def __str__(self):
        status = "bo'sh" if not self.is_busy else "band"
        return f"Model:{self.model}, Brand: {self.brand}, Raqami: {self.seria}, Ishlab chiqarilgan yili: {self.year}, Kunlik tolov: {self.price_per_day}$ | {status}"

class Order:
    def __init__(self, user, car):
        self.user = user
        self.car = car
        self.is_active = True

class Park:
    def __init__(self, title):
        self.title = title
        self.users = []
        self.cars = []
        self.orders = []

    def add_user(self):
        try:
            name = input("Name: ")
            phone = input("Phone: ")
            seria = input("Seria: ")
            age = int(input("Age: "))

            u = User(name, phone, seria, age)
            self.users.append(u)
            print("User qo‘shildi")
        except Exception as e:
            print("Xato:", e)

    def view_users(self):
        for i, u in enumerate(self.users, start=1):
            print(f"{i}. {u.name} {u.phone} {u.seria} {u.age}")

    def update_user(self):
        self.view_users()
        a = int(input("Tahrirlanadigan user: ")) - 1
        if 0 <= a < len(self.users):
            self.users[a].edit()
            print("User yangilandi")
        else:
            print("Noto‘g‘ri tanlov")

    def delete_user(self):
        self.view_users()
        a = int(input("O‘chiriladigan user: ")) - 1
        if 0 <= a < len(self.users):
            if self.users[a].is_admin:
                print("Adminni o‘chirib bo‘lmaydi!")
                return
            self.users.pop(a)
            print("User o‘chirildi")
        else:
            print("Noto‘g‘ri tanlov")

    def add_car(self):
        model = input("Model: ")
        brand = input("Brand: ")
        seria = input("Seria: ")
        year = int(input("Year: "))
        price = int(input("Narx kuniga: "))

        c = Car(model, brand, seria, year, price)
        self.cars.append(c)
        print("Mashina qo‘shildi")

    def view_cars(self):
        for i, c in enumerate(self.cars, start=1):
            print(f"{i}. {c}")

    def public_cars(self):
        print("\n---- Mavjud mashinalar ----")
        for i, c in enumerate(self.cars, start=1):
            if c.is_active:
                print(f"{i}. {c}")
        print()

    def update_car(self):
        self.view_cars()
        a = int(input("Tahrirlanadigan mashina: ")) - 1
        if 0 <= a < len(self.cars):
            car = self.cars[a]
            print("""
1. Model
2. Brand
3. Seria
4. Year
5. Price per day
            """)
            x = input("Tanlang: ")

            if x == "1": car.model = input("Yangi model: ")
            elif x == "2": car.brand = input("Yangi brand: ")
            elif x == "3": car.seria = input("Yangi seria: ")
            elif x == "4": car.year = int(input("Yangi year: "))
            elif x == "5": car.price_per_day = int(input("Yangi narx: "))
            else:
                print("Xato!")
                return
            print("Mashina yangilandi")
        else:
            print("Noto‘g‘ri tanlov")

    def delete_car(self):
        self.view_cars()
        a = int(input("O‘chiriladigan mashina: ")) - 1
        if 0 <= a < len(self.cars):
            if self.cars[a].is_busy:
                print("Band mashinani o‘chirib bo‘lmaydi!")
                return
            self.cars.pop(a)
            print("Mashina o‘chirildi")
        else:
            print("Noto‘g‘ri tanlov")

    def order_car(self, current_user):
        self.public_cars()
        seria = input("Olmoqchi bo‘lgan mashina seriasi: ")

        car = next((c for c in self.cars if c.seria == seria and not c.is_busy), None)
        if not car:
            print("Bo‘sh mashina topilmadi")
            return

        car.is_busy = True
        self.orders.append(Order(current_user, car))
        print(f"{car.model} {current_user.name}ga berildi")

    def login(self):
        name = input("Name: ")
        password = input("Password: ")
        for u in self.users:
            if u.name == name and u.password == password:
                return u
        return None

def admin_panel(p, u):
    while True:
        print("""
1. Add user
2. View users
3. Update user
4. Delete user
5. Add car
6. View cars
7. Update car
8. Delete car
0. Exit
        """)
        x = input("Tanlang: ")
        if x == "1": p.add_user()
        elif x == "2": p.view_users()
        elif x == "3": p.update_user()
        elif x == "4": p.delete_user()
        elif x == "5": p.add_car()
        elif x == "6": p.view_cars()
        elif x == "7": p.update_car()
        elif x == "8": p.delete_car()
        elif x == "0": break
        else:
            print("Xato")


def user_panel(p, u):
    while True:
        print("""
1. Edit profile
2. Public cars
3. Order car
0. Exit
        """)
        x = input("Tanlang: ")
        if x == "1": u.edit()
        elif x == "2": p.public_cars()
        elif x == "3": p.order_car(u)
        elif x == "0": break
        else:
            print("Xato")

park = Park("Park-1")

# --- demo admin va user ---
admin = User("admin", "999999999", "AA1234567", 25)
admin.is_admin = True
park.users.append(admin)

user1 = User("user", "933526547", "BB9876543", 22)
park.users.append(user1)

def main_menu():
    while True:
        print("""
1. Admin sifatida kirish
2. User sifatida kirish
3. Chiqish
        """)
        tanlov = input("Tanlang: ")
        if tanlov == "1":
            user = park.login()
            if user and user.is_admin:
                admin_panel(park, user)
            else:
                print("Login xato yoki admin emas!")
        elif tanlov == "2":
            user = park.login()
            if user and not user.is_admin:
                user_panel(park, user)
            else:
                print("Login xato yoki admin!")
        elif tanlov == "3":
            print("Dastur yakunlandi")
            break
        else:
            print("Xato tanlov!")


main_menu()
