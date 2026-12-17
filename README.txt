Name: Saadhana Durga S
Register Number: 7376252IT316
Project Title: P23 - Hostel Room Allocation

How to Run:
1. Open a terminal in the <RegisterNumber>_P23 folder.
2. Run: python main.py
3. Use the numbered text menu (0 to 6) and enter 0 to exit.

Features Completed:
- Load existing room and student allotment data from rooms.txt and allotment.txt on startup (starts cleanly if files do not exist).
- Save updated data back to rooms.txt and allotment.txt after changes.
- Add rooms with room number, block, floor, type (Single, Double, Triple), and capacity.
- Allot a student (register number, name, year) to a room with a free bed, matching preferred block and room type when possible (with fallback to any room with a free bed), while preventing duplicate allotment of the same student.
- Vacate a student from their current room.
- Transfer a student to another room that has a free bed.
- View vacancies by room, by block, and by room type, along with block occupancy percentage.
- Search a student by register number to view room details and roommates.

Bonus Features Done:
- None

Known Problems:
- Entering non-numeric text at numeric prompts (such as floor or capacity) or using the '|' character inside text inputs is not intercepted by a helper loop in the current version.