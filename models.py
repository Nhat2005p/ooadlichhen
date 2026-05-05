from datetime import datetime
import uuid

class Appointment:
    def __init__(self, name, location, start_time, end_time, appt_id=None):
        self.id = appt_id or str(uuid.uuid4())[:8]
        self.name = name
        self.location = location
        self.start_time = datetime.strptime(start_time, '%Y-%m-%dT%H:%M')
        self.end_time = datetime.strptime(end_time, '%Y-%m-%dT%H:%M')

    def get_duration(self):
        return int((self.end_time - self.start_time).total_seconds() // 60)

class CalendarSystem:
    def __init__(self):
        self.appointments = []
        # Dữ liệu mẫu Group Meeting
        self.group_meetings = [
            {"name": "Họp Lớp", "duration": 60, "location": "DUT Room 101"}
        ]

    def add_appointment(self, appt):
        self.appointments.append(appt)

    def find_conflict(self, start_t, end_t):
        st = datetime.strptime(start_t, '%Y-%m-%dT%H:%M')
        et = datetime.strptime(end_t, '%Y-%m-%dT%H:%M')
        for appt in self.appointments:
            if st < appt.end_time and et > appt.start_time:
                return appt
        return None