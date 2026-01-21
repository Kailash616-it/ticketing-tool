import streamlit as st

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Multi Role Login", page_icon="🔐", layout="centered")

# -------------------- USER DATABASE (DEMO) --------------------
users_db = {
    "User": {"user1": "user123"},
    "Technician": {"tech1": "tech123"},
    "Helpdesk": {"help1": "help123"},
    "Admin": {"admin": "admin123"}
}

# -------------------- SESSION STATE --------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None

# -------------------- LOGIN FUNCTION --------------------
def login(role, login_id, password):
    if login_id in users_db[role] and users_db[role][login_id] == password:
        st.session_state.logged_in = True
        st.session_state.role = role
        st.success(f"{role} login successful!")
    else:
        st.error("Invalid Login ID or Password")

# -------------------- LOGOUT --------------------
def logout():
    st.session_state.logged_in = False
    st.session_state.role = None
    st.experimental_rerun()

# -------------------- MAIN UI --------------------
st.title("🔐 Multi-Role Login System")

if not st.session_state.logged_in:

    role = st.selectbox(
        "Select Login Role",
        ["User", "Technician", "Helpdesk", "Admin"]
    )

    st.subheader(f"{role} Login")

    login_id = st.text_input("Login ID")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        login(role, login_id, password)

else:
    st.success(f"Welcome {st.session_state.role} 🎉")

    st.write("You are successfully logged in.")

    if st.button("Logout"):
        logout()
