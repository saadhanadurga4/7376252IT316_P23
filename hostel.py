import mysql.connector
class Student:
    def __init__(self,reg_no,name,year,gender):
        self.reg_no=reg_no
        self.name=name
        self.year=year
        self.gender=gender
class Room:
    def __init__(self,room_no,block,floor,room_type,capacity):
        self.room_no=room_no
        self.block=block
        self.floor=floor
        self.room_type=room_type
        self.capacity=capacity
class HostelManager:
    def __init__(self):
        self.db=mysql.connector.connect(
            host="localhost",
            user="Saadhana",
            password="2121",
            database="hostel_management"
        )
        self.cursor=self.db.cursor()
    def add_room(self,room):
        self.cursor.execute(
            "SELECT room_no FROM rooms WHERE room_no = %s",
            (room.room_no,)
        )
        result=self.cursor.fetchone()
        if result is not None:
            return False,"Room already exists"
        self.cursor.execute(
            "INSERT INTO rooms VALUES (%s,%s,%s,%s,%s)",
            (
                room.room_no,
                room.block,
                room.floor,
                room.room_type,
                room.capacity
            )
        )
        self.db.commit()
        return True,"Room added successfully"
    def allot_student(self,student):
        if student.gender=="Boy":
            block="A"
        else:
            block="B"
        self.cursor.execute(
            "SELECT room_no FROM students WHERE reg_no = %s",
            (student.reg_no,)
        )
        existing=self.cursor.fetchone()
        if existing is not None and existing[0] is not None:
            return False,"Student is already allotted"
        self.cursor.execute("SELECT * FROM rooms where block=%s",(block,))
        rooms=self.cursor.fetchall()
        chosen=None
        # for r in rooms:
        #     self.cursor.execute(
        #         "SELECT COUNT(*) FROM students WHERE room_no = %s",
        #         (r[0],)
        #     )
        #     occupied=self.cursor.fetchone()[0]
        #     if occupied < r[4]:
        #         if (block == "" or r[1] == block) and \
        #            (room_type == "" or r[3] == room_type):
        #             chosen=r
        #             break
        # if chosen is None:
        for r in rooms:
                self.cursor.execute(
                    "SELECT COUNT(*) FROM students WHERE room_no = %s",
                    (r[0],)
                )
                occupied=self.cursor.fetchone()[0]
                if occupied < r[4]:
                    chosen=r
                    break
        if chosen is None:
            return False,"No rooms available"
        if existing is None:
            self.cursor.execute(
                """INSERT INTO students (reg_no,name,year,gender,room_no)
                 VALUES (%s,%s,%s,%s,%s)""" ,
                (
                    student.reg_no,
                    student.name,
                    student.year,
                    student.gender,
                    chosen[0]
                )
            )
        else:
            self.cursor.execute(
                """UPDATE students
                   SET name=%s,year=%s,gender=%s,room_no=%s
                   WHERE reg_no=%s""",
                (
                    student.name,
                    student.year,
                    student.gender,
                    chosen[0],
                    student.reg_no
                )
            )
        self.db.commit()
        return True,"Student allotted to room " + chosen[0]
    def vacate_student(self,reg_no):
        self.cursor.execute(
            "SELECT room_no FROM students WHERE reg_no = %s",
            (reg_no,)
        )
        student=self.cursor.fetchone()
        if student is None or student[0] is None:
            return False,"Student not found or not allotted"
        self.cursor.execute(
            "UPDATE students SET room_no = NULL WHERE reg_no = %s",
            (reg_no,)
        )
        self.db.commit()
        return True,"Student vacated successfully"
    def transfer_student(self,reg_no,new_no):
        self.cursor.execute(
            "SELECT room_no FROM students WHERE reg_no = %s",
            (reg_no,)
        )
        student=self.cursor.fetchone()
        if student is None or student[0] is None:
            return False,"Student not found or not allotted"
        if student[0] == new_no:
            return False,"Student is already in this room"
        self.cursor.execute(
            "SELECT capacity FROM rooms WHERE room_no = %s",
            (new_no,)
        )
        room=self.cursor.fetchone()
        if room is None:
            return False,"Room not found"
        self.cursor.execute(
            "SELECT COUNT(*) FROM students WHERE room_no = %s",
            (new_no,)
        )
        occupied=self.cursor.fetchone()[0]
        if occupied >= room[0]:
            return False,"Room is full"
        self.cursor.execute(
            "UPDATE students SET room_no = %s WHERE reg_no = %s",
            (new_no,reg_no)
        )
        self.db.commit()
        return True,"Student transferred successfully"
    def vacancies(self):
        self.cursor.execute("SELECT * FROM rooms")
        rooms=self.cursor.fetchall()
        room_data=[]
        blocks={}
        types={}
        block_capacity={}
        block_occupied={}
        for r in rooms:
            self.cursor.execute(
                "SELECT COUNT(*) FROM students WHERE room_no = %s",
                (r[0],)
            )
            occupied=self.cursor.fetchone()[0]
            free=r[4]-occupied
            room_data.append({
                "Room Number":r[0],
                "Block":r[1],
                "Floor":r[2],
                "Room Type":r[3],
                "Capacity":r[4],
                "Occupied":occupied,
                "Free Beds":free
            })
            if r[1] not in blocks:
                blocks[r[1]]=0
                block_capacity[r[1]]=0
                block_occupied[r[1]]=0
            blocks[r[1]]+=free
            block_capacity[r[1]]+=r[4]
            block_occupied[r[1]]+=occupied
            if r[3] not in types:
                types[r[3]]=0
            types[r[3]]+=free
        occupancy={}
        for b in blocks:
            if block_capacity[b] > 0:
                occupancy[b]=round(
                    (block_occupied[b]/block_capacity[b])*100,2
                )
            else:
                occupancy[b]=0
        return room_data,blocks,types,occupancy
    def search_student(self,reg_no):
        self.cursor.execute(
            "SELECT * FROM students WHERE reg_no = %s",
            (reg_no,)
        )
        student=self.cursor.fetchone()
        if student is None:
            return None
        details={
            "Register Number":student[0],
            "Name":student[1],
            "Year":student[2],
            "Room Number":student[4],
            "Gender":student[3]
        }
        if student[4] is None:
            details["Room Details"]=None
            details["Roommates"]=[]
            return details
        self.cursor.execute(
            "SELECT * FROM rooms WHERE room_no = %s",
            (student[4],)
        )
        room=self.cursor.fetchone()
        details["Room Details"]={
            "Room":room[0],
            "Block":room[1],
            "Floor":room[2],
            "Room Type":room[3],
            "Capacity":room[4]
        }
        self.cursor.execute(
            """SELECT name FROM students
               WHERE room_no = %s AND reg_no != %s""",
            (student[4],reg_no)
        )
        roommates=self.cursor.fetchall()
        details["Roommates"]=[s[0] for s in roommates]
        return details
    def dashboard(self):
        self.cursor.execute("SELECT COUNT(*) FROM rooms")
        total_rooms=self.cursor.fetchone()[0]
        self.cursor.execute("SELECT COUNT(*) FROM students")
        total_students=self.cursor.fetchone()[0]
        self.cursor.execute(
            "SELECT COUNT(*) FROM students WHERE room_no IS NOT NULL"
        )
        allotted_students=self.cursor.fetchone()[0]
        self.cursor.execute("SELECT SUM(capacity) FROM rooms")
        total_capacity=self.cursor.fetchone()[0] or 0
        available_beds=total_capacity-allotted_students
        if total_capacity > 0:
            occupancy=round(
                (allotted_students/total_capacity)*100,2
            )
        else:
            occupancy=0
        return {
            "Total Rooms":total_rooms,
            "Total Students":total_students,
            "Available Beds":available_beds,
            "Occupancy":occupancy
        }
    def close(self):
        self.cursor.close()
        self.db.close()
