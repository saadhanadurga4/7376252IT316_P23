
# Name: Saadhana Durga S
# Register Number: 7376252IT316
# Project: P23 - Hostel Room Allocation

class Student:
    def __init__(self, reg_no, name, year):
        self.reg_no = reg_no
        self.name = name
        self.year = year

class Room:
    def __init__(self, room_no, block, floor, room_type, capacity):
        self.room_no = room_no
        self.block = block
        self.floor = floor
        self.room_type = room_type
        self.capacity = capacity
        self.students = []

    def free_beds(self):
        return self.capacity - len(self.students)

    def add_student(self, student):
        if self.free_beds() > 0:
            self.students.append(student)
            return True
        return False

class HostelManager:
    def __init__(self):
        self.rooms = {}

    def load_data(self):
        try:
            with open("rooms.txt", "r") as f:
                for line in f:
                    data = line.strip().split("|")
                    if len(data) == 5:
                        room = Room(data[0], data[1], int(data[2]), data[3], int(data[4]))
                        self.rooms[room.room_no] = room
        except FileNotFoundError:
            pass

        try:
            with open("allotment.txt", "r") as f:
                for line in f:
                    data = line.strip().split("|")
                    if len(data) == 4:
                        room = self.rooms.get(data[0])
                        if room:
                            s = Student(data[1], data[2], data[3])
                            room.add_student(s)
        except FileNotFoundError:
            pass

    def save_rooms(self):
        with open("rooms.txt", "w") as f:
            for room in self.rooms.values():
                f.write(f"{room.room_no}|{room.block}|{room.floor}|{room.room_type}|{room.capacity}\n")

    def save_allotments(self):
        with open("allotment.txt", "w") as f:
            for room in self.rooms.values():
                for s in room.students:
                    f.write(f"{room.room_no}|{s.reg_no}|{s.name}|{s.year}\n")

    def find_student(self, reg_no):
        for room in self.rooms.values():
            for s in room.students:
                if s.reg_no == reg_no:
                    return room, s
        return None, None

def add_room(mgr):
    room_no = input("Enter room number: ").strip()
    if room_no in mgr.rooms:
        print("Room already exists.")
        return

    block = input("Enter block: ").strip().upper()
    floor = int(input("Enter floor: "))
    room_type = input("Enter room type (Single/Double/Triple): ").strip().capitalize()

    if room_type not in ["Single", "Double", "Triple"]:
        print("Invalid room type.")
        return

    capacity = int(input("Enter capacity: "))
    if capacity <= 0:
        print("Capacity must be positive.")
        return

    room = Room(room_no, block, floor, room_type, capacity)
    mgr.rooms[room_no] = room
    mgr.save_rooms()
    print("Room added successfully.")

def allot_student(mgr):
    reg_no = input("Enter register number: ").strip()
    room, student = mgr.find_student(reg_no)

    if room is not None:
        print("Student is already allotted.")
        return

    name = input("Enter student name: ")
    year = input("Enter year: ")
    block = input("Preferred block (Enter for any): ").strip().upper()
    room_type = input("Preferred room type (Enter for any): ").strip().capitalize()

    chosen = None
    for r in mgr.rooms.values():
        if r.free_beds() > 0:
            if (block == "" or r.block == block) and (room_type == "" or r.room_type == room_type):
                chosen = r
                break

    if chosen is None:
        for r in mgr.rooms.values():
            if r.free_beds() > 0:
                chosen = r
                break

    if chosen is None:
        print("No rooms available.")
        return

    s = Student(reg_no, name, year)
    chosen.add_student(s)
    mgr.save_allotments()
    print("Student allotted successfully.")
    print("Room number:", chosen.room_no)

def vacate_student(mgr):
    reg_no = input("Enter register number: ").strip()
    room, student = mgr.find_student(reg_no)

    if room is None:
        print("Student not found.")
        return

    room.students.remove(student)
    mgr.save_allotments()
    print("Student vacated successfully.")

def transfer_student(mgr):
    reg_no = input("Enter register number: ").strip()
    old_room, student = mgr.find_student(reg_no)

    if old_room is None:
        print("Student not found.")
        return

    new_no = input("Enter new room number: ").strip()
    if new_no not in mgr.rooms:
        print("Room not found.")
        return

    new_room = mgr.rooms[new_no]
    if new_room == old_room:
        print("Student is already in this room.")
        return

    if new_room.free_beds() <= 0:
        print("No free beds in this room.")
        return

    old_room.students.remove(student)
    new_room.add_student(student)
    mgr.save_allotments()
    print("Student transferred successfully.")

def vacancies(mgr):
    if len(mgr.rooms) == 0:
        print("No rooms available.")
        return

    print("\n--- VACANCIES BY ROOM ---")
    for r in mgr.rooms.values():
        print("Room:", r.room_no, "| Block:", r.block, "| Type:", r.room_type, "| Free beds:", r.free_beds())

    print("\n--- VACANCIES BY BLOCK ---")
    blocks = {}
    block_cap = {}
    block_occ = {}
    types = {}

    for r in mgr.rooms.values():
        fb = r.free_beds()
        used = len(r.students)

        if r.block not in blocks:
            blocks[r.block] = 0
            block_cap[r.block] = 0
            block_occ[r.block] = 0

        blocks[r.block] += fb
        block_cap[r.block] += r.capacity
        block_occ[r.block] += used

        if r.room_type not in types:
            types[r.room_type] = 0
        types[r.room_type] += fb

    for b in blocks:
        print("Block", b, ":", blocks[b], "free beds")

    print("\n--- VACANCIES BY TYPE ---")
    for t in types:
        print(t, ":", types[t], "free beds")

    print("\n--- BLOCK OCCUPANCY ---")
    for b in block_cap:
        if block_cap[b] > 0:
            percentage = (block_occ[b] / block_cap[b]) * 100
        else:
            percentage = 0.0
        print("Block", b, ":", round(percentage, 2), "% occupied")

def search_student(mgr):
    reg_no = input("Enter register number: ").strip()
    room, student = mgr.find_student(reg_no)

    if room is None:
        print("Student not found.")
        return

    print("\nStudent Details")
    print("Name:", student.name)
    print("Register Number:", student.reg_no)
    print("Year:", student.year)
    print("Room:", room.room_no)
    print("Block:", room.block)
    print("Floor:", room.floor)
    print("Room Type:", room.room_type)
    print("Roommates:")

    found = False
    for s in room.students:
        if s.reg_no != reg_no:
            print(s.name)
            found = True

    if not found:
        print("No roommates.")

def main():
    mgr = HostelManager()
    mgr.load_data()

    while True:
        print("\n===== HOSTEL ROOM ALLOCATION =====")
        print("1. Add Room")
        print("2. Allot Student")
        print("3. Vacate Student")
        print("4. Transfer Student")
        print("5. View Vacancies")
        print("6. Search Student")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_room(mgr)
        elif choice == "2":
            allot_student(mgr)
        elif choice == "3":
            vacate_student(mgr)
        elif choice == "4":
            transfer_student(mgr)
        elif choice == "5":
            vacancies(mgr)
        elif choice == "6":
            search_student(mgr)
        elif choice == "0":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

   


           
                               
