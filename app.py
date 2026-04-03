import streamlit as st

st.title("Event Ticket Booking")

courses = {
    "VIP1": {"name": "VIP Pass", "fee": 5000, "seats": 2},
    "GEN1": {"name": "General Admission", "fee": 1000, "seats": 50}
}

if "registrations" not in st.session_state:
    st.session_state.registrations = []

if "seat_count" not in st.session_state:
    st.session_state.seat_count = {code: 0 for code in courses}

menu = st.sidebar.selectbox("Menu", ["Register", "View All", "Revenue"])

if menu == "Register":

    st.header("Book Ticket")

    name = st.text_input("Student Name")
    roll = st.number_input("Roll Number", min_value=1, step=1)
    course_code = st.selectbox("Select Course", list(courses.keys()))

    if st.button("Register"):
        if name == "":
            st.error("Enter Name")
        else:
            if st.session_state.seat_count[course_code] < courses[course_code]["seats"]:

                st.session_state.registrations.append({
                    "name": name,
                    "roll": roll,
                    "course": courses[course_code]["name"],
                    "fee": courses[course_code]["fee"]
                })

                st.session_state.seat_count[course_code] += 1

                st.success("Registered Successfully!")
            else:
                st.warning("No seats available!")

elif menu == "View All":

    st.header("All Registrations")

    if st.session_state.registrations:
        st.table(st.session_state.registrations)
    else:
        st.info("No students registered yet.")

elif menu == "Revenue":

    st.header("Total Revenue")

    total = sum(r["fee"] for r in st.session_state.registrations)

    st.success(f"Total Revenue: {total}")
