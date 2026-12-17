class Student:
    def __init__(self,reg_no,name,year):
        self.reg_no=reg_no
        self.name=name
        self.year=year
    def __str__(self):
         return f"{self.name} ({self.year} year)"
class Room:
    def __init__(self,room_no,block,floor,room_type,capacity):
        self.room_no=room_no
        self.block=block
        self.floor=floor
        self.room_type=room_type
        self.capacity=capacity
        self.occupants=[]
    def __str__(self):
        return f"{self.room_no} ({self.block} block)"
    
    def free_bed(self):
        return self.capacity-(len(self.occupants))
    def has_free_beds(self):
        if self.free_bed()>0:
            return True
        else:
            return False
    def add_student(self,student):
        if self.has_free_beds():
            self.occupants.append(student)
            return True
        else:
            return False
    def remove_student(self,reg_no):
        for s in self.occupants:
            if s.reg_no==reg_no:
                self.occupants.remove(s)
                return s
        return None 
class HostelManager:
    def __init__(self):
        self.rooms={}
        self.rooms_file="rooms.txt"
        self.allotment_file="allotment.txt"
    def load_rooms(self):
        try:
            with open(self.rooms_file,"r") as f:
                for line in f:
                    clean=line.strip()
                    if clean:
                        room_no,reg_no,name,year=clean.split("|")
                        room=Room(room_no,block,int(floor),room_type,int(capacity))
                        self.rooms[room_no]=room 
        except FileNotFoundError:
            return error
            
    def load_allotments(self):
        try:
            with open(self.allotment_file,"r") as f:
                for line in f:
                    clean=line.strip()
                    if clean:
                        clean.split("|")
                        room=self.rooms.get(room_no)
                        if room:
                            student=Student(reg_no,name,year)
                            room.add_student(student)
                        
        except  FileNotFoundError:
            return Error
   


           
                               
