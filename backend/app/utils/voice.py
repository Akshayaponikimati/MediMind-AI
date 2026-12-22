import pyttsx3


def speak_reminder(medicine_name, dosage):
    engine = pyttsx3.init()

    message = f"Hello! It is time to take your {medicine_name}, {dosage}. Please remember to take your medicine."

    engine.say(message)
    engine.runAndWait()

    return message


def generate_reminder(medicine):
    medicine_name = medicine.name
    dosage = medicine.dosage

    message = f"It is time to take your {medicine_name}, {dosage}."

    return message
