import streamlit as st
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from twilio.rest import Client
import os

# ---------- CONFIG ----------
TWILIO_ACCOUNT_SID = st.secrets["TWILIO_ACCOUNT_SID"]
TWILIO_AUTH_TOKEN = st.secrets["TWILIO_AUTH_TOKEN"]
TWILIO_PHONE = st.secrets["TWILIO_PHONE"]

# ---------- PDF GENERATION ----------
def generate_marksheet(student_name, marks):
    file_name = f"{student_name}_marksheet.pdf"
    doc = SimpleDocTemplate(file_name)
    styles = getSampleStyleSheet()

    elements = []
    elements.append(Paragraph(f"<b>Marksheet</b><br/>{student_name}", styles["Title"]))

    table_data = [["Subject", "Marks"]]
    for subject, mark in marks.items():
        table_data.append([subject, mark])

    table = Table(table_data)
    table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey)
    ]))

    elements.append(table)
    doc.build(elements)

    return file_name

# ---------- SMS ----------
def send_sms(parent_phone, student_name):
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    message = client.messages.create(
        body=f"Marksheet generated for {student_name}. Please collect/download from school.",
        from_=TWILIO_PHONE,
        to=parent_phone
    )
    return message.sid

# ---------- STREAMLIT UI ----------
st.title("📘 Student Marksheet Generator")

student_name = st.text_input("Student Name")
parent_phone = st.text_input("Parent Phone Number (+countrycode)")

marks = {
    "Maths": st.number_input("Maths", 0, 100, 75),
    "Science": st.number_input("Science", 0, 100, 80),
    "English": st.number_input("English", 0, 100, 70)
}

if st.button("Generate Marksheet & Send SMS"):
    if student_name and parent_phone:
        pdf = generate_marksheet(student_name, marks)
        send_sms(parent_phone, student_name)

        with open(pdf, "rb") as f:
            st.download_button(
                "⬇ Download Marksheet",
                f,
                file_name=pdf,
                mime="application/pdf"
            )

        st.success("Marksheet generated and SMS sent ✅")
    else:
        st.error("Please enter all details")
