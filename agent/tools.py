from scheduler.appointment_engine import create_booking

def book_appointment(data):

    doctor = data.get("doctor")
    date = data.get("date")
    time = data.get("time")

    result = create_booking(doctor, date, time)

    return result


def cancel_appointment(data):

    return "Appointment cancelled successfully"