# ----------------------------- 1 -----------------------------
#   "Texnika" parent klass. Konstruktorida esa (brand, model, type) parametrlari bor.
#     info() - (brand, model, type) ni print qilib beradi.

#   "Notebooks" child klassi bor. Unda konstruktirida qo'shimcha (video_card, ram, display).
#     more_info() - (brand, model, type, video_card, ram, display) ni print qilib beradi.
    
#   "Televisions" child klassi bor. Unda konstruktirida (size, display) parametrlari bor.
#     more_info() - (brand, model, type, size, display) ni print qilib beradi.
  
#   "Smartphones" child klassi bor. Unda konstruktirida (size, sim_count) parametrlari bor.
#     more_info() - (brand, model, type, size, sim_count) ni print qilib beradi.

class Texnika:
    def __init__(self, brand, model, type):
        self.brand = brand
        self.model = model
        self.type = type

    def info(self):
        print(f"TEXNIKA -> Brand: {self.brand} | Model: {self.model} | Type: {self.type}")

class Notebooks(Texnika):
    def __init__(self, brand, model, type, video_card, ram, display):
        super().__init__(brand, model, type)
        self.video_card = video_card
        self.ram = ram
        self.display = display

    def more_info(self):        
        print(f"NOTEBOOKS -> Brand: {self.brand} | Model: {self.model} | Type: {self.type} | Video Card: {self.video_card} | RAM: {self.ram} | Display: {self.display}")

    
class Televisions(Texnika):
    def __init__(self, brand, model, type, size, display):
        super().__init__(brand, model, type)
        self.size = size
        self.display = display

    def more_info(self):
        print(f"TELEVISIONS -> Brand: {self.brand} | Model: {self.model} | Type: {self.type} | Size: {self.size} | Display: {self.display}")

class Smartphones(Texnika):
    def __init__(self, brand, model, type, size, sim_count):
        super().__init__(brand, model, type)
        self.size = size
        self.sim_count = sim_count

    
    def more_info(self):
        print(f"SMARTPHONES -> Brand: {self.brand} | Model: {self.model} | Type: {self.type} | Size: {self.size} | Sim Count: {self.sim_count}")

texnika = Texnika(
    brand="Samsung",
    model="General",
    type="Electronics"
)

notebook = Notebooks(
    brand="Asus",
    model="ROG Strix",
    type="Laptop",
    video_card="RTX 4060",
    ram="16GB",
    display="15.6 inch"
)

television = Televisions(
    brand="LG",
    model="OLED C3",
    type="TV",
    size="55 inch",
    display="OLED"
)

smartphone = Smartphones(
    brand="Apple",
    model="iPhone 15",
    type="Phone",
    size="6.1 inch",
    sim_count=2
)

texnika.info()
notebook.more_info()
television.more_info()
smartphone.more_info()

# TEXNIKA -> Brand: Samsung | Model: General | Type: Electronics
# NOTEBOOKS -> Brand: Asus | Model: ROG Strix | Type: Laptop | Video Card: RTX 4060 | RAM: 16GB | Display: 15.6 inch
# TELEVISIONS -> Brand: LG | Model: OLED C3 | Type: TV | Size: 55 inch | Display: OLED
# SMARTPHONES -> Brand: Apple | Model: iPhone 15 | Type: Phone | Size: 6.1 inch | Sim Count: 2


# ----------------------------- 2 -----------------------------
#   "Transport" parent klass. Konstruktorida esa (brand, model, type) parametrlari bor.
#     info() - (brand, model, type) ni print qilib beradi.
    
#   "ElentroCars" - child klassi bor. Unda konstruktirida qo'shimcha (battery_life, chargin_time).
#     more_info() - (brand, model, type, battery_life, chargin_time) ni print qilib beradi.

#   "SportCars" - child klassi bor. Unda konstruktirida qo'shimcha (motor, color).
#     more_info() - (brand, model, type, motor, color) ni print qilib beradi.
    
#   "Truck" - child klassi bor. Unda konstruktirida qo'shimcha (motor, height, long, wieght).
#     more_info() - (brand, model, type, height, long, wieght) ni print qilib beradi.

class Transport:
    def __init__(self, brand, model, type):
        self.brand = brand
        self.model = model
        self.type = type

    def info(self):
        print(f"TRANSPORT -> Brand: {self.brand} | Model: {self.model} | Type: {self.type}")

class ElentroCars(Transport):
    def __init__(self, brand, model, type, battery_life, chargin_time):
        super().__init__(brand, model, type)
        self.battery_life = battery_life
        self.chargin_time = chargin_time

    def more_info(self):        
        print(f"ELECTRO CARS -> Brand: {self.brand} | Model: {self.model} | Type: {self.type} | Battery Life: {self.battery_life} | Charging Time: {self.chargin_time}")

    
class SportCars(Transport):
    def __init__(self, brand, model, type, motor, color):
        super().__init__(brand, model, type)
        self.motor = motor
        self.color = color

    def more_info(self):
        print(f"SPORT CARS -> Brand: {self.brand} | Model: {self.model} | Type: {self.type} | Motor: {self.motor} | Color: {self.color}")

class Truck(Transport):
    def __init__(self, brand, model, type, motor, height, long, weight):
        super().__init__(brand, model, type)
        self.motor = motor
        self.height = height
        self.long = long
        self.weight = weight

    
    def more_info(self):
        print(f"TRUCK -> Brand: {self.brand} | Model: {self.model} | Type: {self.type} | Motor: {self.motor} | Height: {self.height} | Long: {self.long} | Weight: {self.weight}")

transport = Transport(
    brand="Chevrolet",
    model="Cobalt",
    type="Sedan"
)

elentroCars = ElentroCars(
    brand="Tesla",
    model="Model S",
    type="Electric",
    battery_life="600 km",
    chargin_time="1 hour"
)

sportCars = SportCars(
    brand="Ferrari",
    model="F8",
    type="Sport",
    motor="V8",
    color="Red"
)

truck = Truck(
    brand="MAN",
    model="TGX",
    type="Truck",
    motor="12.4L",
    height="4m",
    long="12m",
    weight="18 ton"
)

transport.info()
elentroCars.more_info()
sportCars.more_info()
truck.more_info()

# TRANSPORT -> Brand: Chevrolet | Model: Cobalt | Type: Sedan
# ELECTRO CARS -> Brand: Tesla | Model: Model S | Type: Electric | Battery Life: 600 km | Charging Time: 1 hour
# SPORT CARS -> Brand: Ferrari | Model: F8 | Type: Sport | Motor: V8 | Color: Red
# TRUCK -> Brand: MAN | Model: TGX | Type: Truck | Motor: 12.4L | Height: 4m | Long: 12m | Weight: 18 ton

# # ----------------------------- 3 -----------------------------
#   "University" - parent klass. Konstruktorida esa (university) parametrlari bor.
#     info() - (university) ni print qilib beradi.
    
#   "Staff" - child klass. Unda konstruktirida qo'shimcha (first_name, last_name, age) parametrlari bor.
#     staff_info() - (university, first_name, last_name, age) ni print qilib beradi.
  
#   "Student" - child klass. U "Staff" dan vorislik oladi. Unda konstruktirida qo'shimcha (group) parametrlari bor.
#     more_info() - (university, first_name, last_name, age, group) ni print qilib beradi.
    
#   "Teacher" - child klass. U "Staff" dan vorislik oladi. Unda konstruktirida qo'shimcha (position, subject) parametrlari bor.
#     more_info() - (university, first_name, last_name, position, subject) ni print qilib beradi.
  
#   "OtherStaff" - child klass. U "Staff" dan vorislik oladi. Unda konstruktirida qo'shimcha (position) parametrlari bor.
#     more_info() - (university, first_name, last_name, position,) ni print qilib beradi.

class University:
    def __init__(self, university):
        self.university = university

    def info(self):
        print(f"UNIVERSITY -> University: {self.university}.")

class Staff(University):
    def __init__(self, university, first_name, last_name, age):
        super().__init__(university)
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def staff_info(self):
        print(f"STAFF -> University: {self.university} | First Name: {self.first_name} | Last Name: {self.last_name} | Age: {self.age}.")

class Student(Staff):
    def __init__(self, university, first_name, last_name, age, group):
        super().__init__(university, first_name, last_name, age)
        self.group = group

    def more_info(self):
        print(f"STUDENT -> University: {self.university} | First Name: {self.first_name} | Last Name: {self.last_name} | Age: {self.age} | Group: {self.group}.")

class Teacher(Staff):
    def __init__(self, university, first_name, last_name, age, position, subject):
        super().__init__(university, first_name, last_name, age)
        self.position = position
        self.subject = subject

    def more_info(self):
        print(f"TEACHER -> University: {self.university} | First Name: {self.first_name} | Last Name: {self.last_name} | Position: {self.position} | Subject: {self.subject}.")

    
class OtherStaff(Staff):
    def __init__(self, university, first_name, last_name, age, position):
        super().__init__(university, first_name, last_name, age)
        self.position = position

    def more_info(self):
        print(f"OTHER STAFF -> University: {self.university} | First Name: {self.first_name} | Last Name: {self.last_name} | Position: {self.position}.")

university = University(
    "MIT",
)

student = Student(
    "MIT",
    "Ali",
    "Valiyev",
    20,
    "CS-101"
)

teacher = Teacher(
    "MIT",
    "John",
    "Smith",
    40,
    "Professor",
    "Python"
)

other_staff = OtherStaff(
    "MIT",
    "Bob",
    "Brown",
    35,
    "Administrator"
)

university.info()
student.more_info()
teacher.more_info()
other_staff.more_info()

# UNIVERSITY -> University: MIT.
# STUDENT -> University: MIT | First Name: Ali | Last Name: Valiyev | Age: 20 | Group: CS-101.
# TEACHER -> University: MIT | First Name: John | Last Name: Smith | Position: Professor | Subject: Python.
# OTHER STAFF -> University: MIT | First Name: Bob | Last Name: Brown | Position: Administrator.
        

# ----------------------------- 4 -----------------------------
# "Object" - child klass. U "University" dan vorislik oladi. Unda konstruktirida qo'shimcha (name) parametrlari bor.
#   object_info() - (university, name) ni print qilib beradi.
  
#  "Computer" - child klass. U "Object" dan vorislik oladi. Unda konstruktirida qo'shimcha (soni, tizimi, holati) parametrlari bor.
#   object_more_info() - (university, name, soni, tizimi, holati) ni print qilib beradi.
    
#  "Mebel" - child klass. U "Object" dan vorislik oladi. Unda konstruktirida qo'shimcha (soni, turi, holati) parametrlari bor.
#   object_more_info() - (university, name, soni, turi, holati) ni print qilib beradi.


class University:
    def __init__(self, university):
        self.university = university

    def info(self):
        print(f"UNIVERSITY -> University: {self.university}.")

class Object(University):
    def __init__(self, university, name):
        super().__init__(university)
        self.name = name

    def object_info(self):
        print(f"OBJECT -> University: {self.university} | Name: {self.name}.")

class Computer(Object):
    def __init__(self, university, name, soni, tizimi, holati):
        super().__init__(university, name)
        self.soni = soni
        self.tizimi = tizimi
        self.holati = holati

    def object_more_info(self):
        print(f"COMPUTER -> University: {self.university} | Name: {self.name} | Soni: {self.soni} | Tizimi: {self.tizimi} | Holati: {self.holati}.")

class Mebel(Object):
    def __init__(self, university, name, soni, turi, holati):
        super().__init__(university, name)
        self.soni = soni
        self.turi = turi
        self.holati = holati

    def object_more_info(self):
        print(f"MEBEL -> University: {self.university} | Name: {self.name} | Soni: {self.soni} | Turi: {self.turi} | Holati: {self.holati}.")


university = University(
    "MIT",
)

object = Object(
    "MIT",
    "Projector"
)

computer = Computer(
    university="TATU",
    name="Computer Lab",
    soni=25,
    tizimi="Windows 11",
    holati="Yangi"
)

mebel = Mebel(
    university="TATU",
    name="Desk",
    soni=40,
    turi="Yog‘och",
    holati="Yaxshi"
)

university.info()
object.object_info()
computer.object_more_info()
mebel.object_more_info()

# OTHER STAFF -> University: MIT | First Name: Bob | Last Name: Brown | Position: Administrator.
# UNIVERSITY -> University: MIT.
# OBJECT -> University: MIT | Name: Projector.
# COMPUTER -> University: TATU | Name: Computer Lab | Soni: 25 | Tizimi: Windows 11 | Holati: Yangi.
# MEBEL -> University: TATU | Name: Desk | Soni: 40 | Turi: Yog‘och | Holati: Yaxshi.