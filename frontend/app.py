import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/students"

st.set_page_config(page_title="🎓 Student Management", layout="centered")
st.title("🎓 Student Management Dashboard")

st.markdown("---")

# ---- Show Students Section ----
st.subheader("📋 Existing Students")

try:
    response = requests.get(API_URL)
    if response.status_code == 200:
        students = response.json()
        if students:
            for student in students:
                with st.container():
                    st.markdown(f"""
                    <div style="background-color: #f9f9f9; padding: 10px; border-radius: 10px; margin-bottom: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
                        <b>Name:</b> {student.get('name', 'N/A')}<br>
                        <b>Roll No:</b> {student.get('roll_no', 'N/A')}<br>
                        <b>Course:</b> {student.get('course', 'N/A')}<br>
                        <b>Department:</b> {student.get('department', 'N/A')}<br>
                        <b>Year:</b> {student.get('year', 'N/A')}<br>
                        <b>College:</b> {student.get('college', 'N/A')}
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.info("No students found.")
    else:
        st.error("❌ Failed to load students from server.")
except Exception as e:
    st.error(f"⚠️ Error fetching students: {e}")

st.markdown("---")

# ---- Add Student Section ----
st.subheader("➕ Add New Student")

with st.form("add_student_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name")
        course = st.text_input("Course")
        year = st.number_input("Year", min_value=1, max_value=5, step=1)
    with col2:
        roll_no = st.number_input("Roll No", step=1)
        department = st.text_input("Department")
        college = st.text_input("College")

    submitted = st.form_submit_button("✅ Add Student")

    if submitted:
        if not name or not course or not department or not college:
            st.warning("⚠️ Please fill all the fields.")
        else:
            student_data = {
                "name": name,
                "roll_no": int(roll_no),
                "course": course,
                "department": department,
                "year": int(year),
                "college": college,
            }
            try:
                res = requests.post(API_URL, json=student_data)
                if res.status_code == 200:
                    st.success("🎉 Student added successfully!")
                    st.rerun()
                else:
                    st.error(f"❌ Failed to add student: {res.json()}")
            except Exception as e:
                st.error(f"⚠️ Error: {e}")
