import streamlit as st
from hostel import Student,Room,HostelManager

st.set_page_config(
    page_title="Hostel Room Allocation",
    page_icon="🏨",
    layout="wide"
)

if "manager" not in st.session_state:
    st.session_state.manager=HostelManager()

mgr=st.session_state.manager
st.title("🏨 Hostel Room Allocation System")
st.sidebar.title("Navigation")

menu=st.sidebar.selectbox(
    "Choose an option",
    ["Dashboard","Add Room","Allot Student","Vacate Student","Transfer Student","View Vacancies","Search Student"]
)

if menu=="Dashboard":
    st.header("Dashboard Overview")
    data=mgr.dashboard()
    col1,col2,col3,col4=st.columns(4)
    col1.metric("Total Rooms",data["Total Rooms"])
    col2.metric("Total Students",data["Total Students"])
    col3.metric("Available Beds",data["Available Beds"])
    col4.metric("Occupancy",str(data["Occupancy"])+"%")
    st.subheader("Welcome!")
    st.write("Manage hostel rooms, student allocations and room vacancies from this application.")

elif menu=="Add Room":
    st.header("Add New Room")
    with st.form("room_form"):
        room_no=st.text_input("Room Number")
        block=st.text_input("Block")
        floor=st.number_input("Floor",min_value=0,step=1)
        room_type=st.selectbox("Room Type",["Single","Double","Triple"])
        capacity_map = {"Single":1,
            "Double":2,
            "Triple":3
            }
        capacity = capacity_map[room_type]
        # capacity=st.number_input("Capacity",min_value=1,step=1)
        submit=st.form_submit_button("Add Room")

        if submit:
            if room_no.strip()=="" or block.strip()=="":
                st.error("Please fill all required fields")
            else:
                room=Room(room_no.strip(),
                          block.strip().upper(),
                          int(floor),room_type,
                          int(capacity)
                )
                success,message=mgr.add_room(room)
                if success:
                    st.success(message)
                else:
                    st.error(message)

elif menu=="Allot Student":
    st.header("Allot Student to Room")
    with st.form("allot_form"):
        reg_no=st.text_input("Register Number")
        name=st.text_input("Student Name")
        year=st.text_input("Year")
        # block=st.text_input("Preferred Block (Optional)")
        # room_type=st.selectbox("Preferred Room Type",["Any","Single","Double","Triple"])
        gender=st.selectbox("Gender",["Boy","Girl"])
        submit=st.form_submit_button("Allot Student")

        if submit:
            if reg_no.strip()=="" or name.strip()=="" or year.strip()=="":
                st.error("Please fill all student details")
            else:
                student=Student(reg_no.strip(),name.strip(),year.strip(),gender.strip())
                # if room_type=="Any":
                #     room_type=""
                success,message=mgr.allot_student(student)
                if success:
                    st.success(message)
                else:
                    st.error(message)

elif menu=="Vacate Student":
    st.header("Vacate Student Room")
    with st.form("vacate_form"):
        reg_no=st.text_input("Register Number")
        submit=st.form_submit_button("Vacate Room")

        if submit:
            if reg_no.strip()=="":
                st.error("Enter register number")
            else:
                success,message=mgr.vacate_student(reg_no.strip())
                if success:
                    st.success(message)
                else:
                    st.error(message)

elif menu=="Transfer Student":
    st.header("Transfer Student")
    with st.form("transfer_form"):
        reg_no=st.text_input("Student Register Number")
        new_no=st.text_input("New Room Number")
        submit=st.form_submit_button("Transfer Student")

        if submit:
            if reg_no.strip()=="" or new_no.strip()=="":
                st.error("Please fill all fields")
            else:
                success,message=mgr.transfer_student(reg_no.strip(),new_no.strip())
                if success:
                    st.success(message)
                else:
                    st.error(message)
elif menu=="View Vacancies":
    st.header("Room Vacancy Details")
    room_data,blocks,types,occupancy=mgr.vacancies()

    if len(room_data)==0:
        st.warning("No rooms available")
    else:
        st.subheader("Vacancies by Room")
        st.dataframe(room_data,use_container_width=True)
        st.subheader("Vacancies by Block")

        for block_name,free in blocks.items():
            st.write(f"Block {block_name}: {free} free beds")

        st.subheader("Vacancies by Room Type")

        for room_type,free in types.items():
            st.write(f"{room_type}: {free} free beds")

        st.subheader("Block Occupancy")

        for block_name,percentage in occupancy.items():
            st.write(f"Block {block_name}: {percentage}% occupied")
            st.progress(percentage/100)

elif menu=="Search Student":
    st.header("Search Student Details")
    with st.form("search_form"):
        reg_no=st.text_input("Enter Register Number")
        submit=st.form_submit_button("Search")

        if submit:
            if reg_no.strip()=="":
                st.error("Enter register number")
            else:
                student=mgr.search_student(reg_no.strip())
                if student is None:
                    st.error("Student not found")
                else:
                    st.subheader("Student Details")
                    st.write("**Register Number:**",student["Register Number"])
                    st.write("**Name:**",student["Name"])
                    st.write("**Year:**",student["Year"])
                    st.write("**Gender:**",student["Gender"])

                    if student["Room Details"] is None:
                        st.warning("Student has no room allotment")
                    else:
                        st.subheader("Room Details")
                        st.write("**Room Number:**",student["Room Details"]["Room"])
                        st.write("**Block:**",student["Room Details"]["Block"])
                        st.write("**Floor:**",student["Room Details"]["Floor"])
                        st.write("**Room Type:**",student["Room Details"]["Room Type"])
                        st.subheader("Roommates")

                        if len(student["Roommates"])==0:
                            st.info("No roommates")
                        else:
                            for roommate in student["Roommates"]:
                                st.write("•",roommate)


