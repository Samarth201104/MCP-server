import requests
import streamlit as st

API_URL = "http://127.0.0.1:8001"

st.set_page_config(
    page_title="Employee Management",
    page_icon="👨‍💼",
    layout="wide"
)

st.title("👨‍💼 Employee Management Dashboard")

menu = st.sidebar.radio(
    "Menu",
    [
        "View Employees",
        "Add Employee"
    ]
)

# ============================================================
# VIEW EMPLOYEES
# ============================================================

if menu == "View Employees":

    st.header("📋 Employee Records")

    response = requests.get(f"{API_URL}/employees")

    if response.status_code == 200:

        employees = response.json()

        if not employees:
            st.info("No employees found.")
            st.stop()

        header = st.columns([0.7,2,2,2,2,1,1])

        header[0].markdown("**ID**")
        header[1].markdown("**Name**")
        header[2].markdown("**Department**")
        header[3].markdown("**Salary**")
        header[4].markdown("**City**")
        header[5].markdown("**Update**")
        header[6].markdown("**Delete**")

        st.divider()

        for emp in employees:

            col = st.columns([0.7,2,2,2,2,1,1])

            col[0].write(emp["id"])
            col[1].write(emp["name"])
            col[2].write(emp["department"])
            col[3].write(emp["salary"])
            col[4].write(emp["city"])

            # ---------------- Update ----------------

            if col[5].button("✏️", key=f"edit_{emp['id']}"):

                st.session_state["edit_employee"] = emp

            # ---------------- Delete ----------------

            if col[6].button("🗑️", key=f"delete_{emp['id']}"):

                requests.delete(
                    f"{API_URL}/employees/{emp['id']}"
                )

                st.success("Employee Deleted Successfully")

                st.rerun()

        # ===================================================
        # UPDATE FORM
        # ===================================================

        if "edit_employee" in st.session_state:

            emp = st.session_state["edit_employee"]

            st.divider()

            st.subheader("✏️ Update Employee")

            with st.form("update_form"):

                name = st.text_input(
                    "Name",
                    value=emp["name"]
                )

                email = st.text_input(
                    "Email",
                    value=emp["email"]
                )

                department = st.text_input(
                    "Department",
                    value=emp["department"]
                )

                salary = st.number_input(
                    "Salary",
                    value=int(emp["salary"])
                )

                city = st.text_input(
                    "City",
                    value=emp["city"]
                )

                save = st.form_submit_button("Save Changes")

                if save:

                    payload = {

                        "name": name,
                        "email": email,
                        "department": department,
                        "salary": salary,
                        "city": city

                    }

                    requests.put(

                        f"{API_URL}/employees/{emp['id']}",

                        json=payload

                    )

                    del st.session_state["edit_employee"]

                    st.success("Employee Updated Successfully")

                    st.rerun()

    else:

        st.error("Unable to fetch employees.")


# ============================================================
# ADD EMPLOYEE
# ============================================================

elif menu == "Add Employee":

    st.header("➕ Add Employee")

    with st.form("add_employee"):

        name = st.text_input("Name")

        email = st.text_input("Email")

        department = st.text_input("Department")

        salary = st.number_input(
            "Salary",
            min_value=0
        )

        city = st.text_input("City")

        submit = st.form_submit_button("Add Employee")

        if submit:

            payload = {

                "name": name,
                "email": email,
                "department": department,
                "salary": salary,
                "city": city

            }

            response = requests.post(

                f"{API_URL}/employees",

                json=payload

            )

            if response.status_code == 200:

                st.success("Employee Added Successfully")

                st.rerun()

            else:

                st.error("Failed to add employee.")