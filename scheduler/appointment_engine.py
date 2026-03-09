appointments = []

def create_booking(doctor, date, time):

    for a in appointments:
        if a["doctor"] == doctor and a["date"] == date and a["time"] == time:
            return "Slot already booked"

    booking = {
        "doctor": doctor,
        "date": date,
        "time": time
    }

    appointments.append(booking)

    return f"Appointment booked with {doctor} on {date} at {time}"