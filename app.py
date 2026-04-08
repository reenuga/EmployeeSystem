import streamlit as st
from employee_module import Employee, Manager, Intern

st.title("💼 Employee Salary & Bonus System")

# INPUT
name = st.text_input("Enter Employee Name")
role = st.selectbox("Select Role", ["Manager", "Staff", "Intern"])
salary = st.number_input("Enter Salary", min_value=0.0)
department = st.text_input("Enter Department")

# BUTTON
if st.button("Calculate Salary"):
    try:
        if name == "" or department == "":
            raise ValueError("All fields must be filled!")

        # OBJECT CREATION
        if role == "Manager":
            emp = Manager(name, role, salary, department)
        elif role == "Intern":
            emp = Intern(name, role, salary, department)
        else:
            emp = Employee(name, role, salary, department)

        total_salary = emp.compute_salary()

        st.success("✅ Calculation Successful!")
        st.write(emp.display_info())
        st.write(f"💰 Total Salary: RM {total_salary:.2f}")

    except ValueError as e:
        st.error(f"⚠️ Error: {e}")

    except Exception as e:
        st.error(f"Unexpected Error: {e}")