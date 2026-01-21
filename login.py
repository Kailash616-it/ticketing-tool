import streamlit as st

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="User Support Portal", page_icon="🧑‍💼")

# -------------------- DEMO USER CREDENTIALS --------------------
USER_CREDENTIALS = {
    "user1": "user123"
}

# -------------------- SESSION STATE --------------------
if "user_logged_in" not in st.session_state:
    st.session_state.user_logged_in = False

# -------------------- LOGIN FUNCTION --------------------
def user_login(login_id, password):
    if login_id in USER_CREDENTIALS and USER_CREDENTIALS[login_id] == password:
        st.session_state.user_logged_in = True
        st.success("Login successful")
    else:
        st.error("Invalid Login ID or Password")

# -------------------- LOGOUT FUNCTION --------------------
def logout():
    st.session_state.user_logged_in = False
    st.experimental_rerun()

# -------------------- UI --------------------
st.title("🧑‍💼 User Support Portal")

# -------------------- LOGIN PAGE --------------------
if not st.session_state.user_logged_in:
    st.subheader("User Login")

    login_id = st.text_input("Login ID")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user_login(login_id, password)

# -------------------- USER PAGE --------------------
else:
    st.subheader("Raise a Support Ticket")

    employee_id = st.text_input("Employee ID")
    department = st.text_input("Department Name")
    designation = st.text_input("Designation")

    issue_type = st.selectbox(
        "Issue Related To",
        ["Website", "Application", "Hardware", "Software"]
    )

    problem_description = st.text_area("Problem Description")

    if st.button("Submit Issue"):
        if employee_id and department and designation and problem_description:
            st.success("Your issue has been submitted successfully ✅")

            # You can save this data to a database here
            st.write("### Submitted Details")
            st.write(f"**Employee ID:** {employee_id}")
            st.write(f"**Department:** {department}")
            st.write(f"**Designation:** {designation}")
            st.write(f"**Issue Type:** {issue_type}")
            st.write(f"**Problem Description:** {problem_description}")
        else:
            st.warning("Please fill in all required fields")

    st.divider()

    if st.button("Logout"):
        logout()
