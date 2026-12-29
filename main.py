appointments = []

def book_appointment(patient, doctor, date):
    appointment = {"patient": patient, "doctor": doctor, "date": date}
    appointments.append(appointment)
    print("Appointment booked for", patient, "with", doctor, "on", date)

def view_appointments():
    print("All Appointments:")
    for appointment in appointments:
        print(appointment["patient"], "-", appointment["doctor"], "-", appointment["date"])

def cancel_appointment(patient):
    for appointment in appointments:
        if appointment["patient"] == patient:
            appointments.remove(appointment)
            print("Appointment cancelled for", patient)
            return
    print("No appointment found for", patient)

book_appointment("Keshav", "Dr. Sharma", "2026-12-30")
book_appointment("Rahul", "Dr. Verma", "2026-12-31")
view_appointments()
cancel_appointment("Rahul")
view_appointments()
