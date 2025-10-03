import uuid

def create_meet_event_dummy(start_time, summary="Dietitian Appointment"):
    dummy_link = f"https://meet.google.com/{str(uuid.uuid4())[:3]}-{str(uuid.uuid4())[:4]}-{str(uuid.uuid4())[:3]}"
    return dummy_link
