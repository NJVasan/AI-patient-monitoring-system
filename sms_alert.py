from twilio.rest import Client

# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# PASTE YOUR NEW TWILIO ACCOUNT DETAILS HERE
# (from new Twilio console dashboard)
# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

account_sid = "AC7be64cb09d18c7b079a7f3bc75455024"
auth_token = "26ca92b6bc4dc1ef751ec64304f62e5d"

print("Using Twilio SID:", account_sid)

client = Client(account_sid, auth_token)


def send_sms_alert(name, department, heart_rate, spo2, temperature, message_body, caretakers):

    full_message = f"""
🚨 AI PATIENT MONITOR ALERT 🚨

Patient Name: {name}
Department: {department}

Heart Rate: {heart_rate} bpm
SpO2: {spo2}%
Temperature: {temperature} °C

{message_body}

Immediate medical attention required.
"""

    for phone in caretakers:

        if not phone:
            continue

        # ensure +91 format
        if not phone.startswith("+"):
            phone = "+91" + phone[-10:]

        try:
            client.messages.create(
                body=full_message,
                from_="whatsapp:+14155238886",
                to=f"whatsapp:{phone}"
            )
            print("Message sent to", phone)

        except Exception as e:
            print("Failed to send to", phone, ":", e)
