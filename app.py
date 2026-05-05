from flask import Flask, render_template, request, redirect, url_for, session
from models import Appointment, CalendarSystem

app = Flask(__name__)
app.secret_key = 'ooad_secret_key'
calendar = CalendarSystem()

@app.route('/')
def index():
    return render_template('index.html', appointments=calendar.appointments)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        data = request.form
        # Lưu dữ liệu tạm vào session để xử lý qua các trang
        session['temp_data'] = data
        
        # 1. Kiểm tra logic: Trùng thời gian
        conflict = calendar.find_conflict(data['start_time'], data['end_time'])
        if conflict:
            return render_template('conflict.html', conflict=conflict)
        
        # 2. Kiểm tra logic: Group Meeting (Trang 4)
        new_appt = Appointment(data['name'], data['location'], data['start_time'], data['end_time'])
        for gm in calendar.group_meetings:
            if gm['name'] == data['name'] and gm['duration'] == new_appt.get_duration():
                return render_template('group_check.html', gm=gm)

        # Nếu không vấn đề gì -> Lưu
        calendar.add_appointment(new_appt)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/confirm_replace')
def confirm_replace():
    data = session.get('temp_data')
    # Xử lý thay thế: Xóa cái cũ, thêm cái mới
    conflict = calendar.find_conflict(data['start_time'], data['end_time']) # type: ignore
    if conflict: calendar.appointments.remove(conflict)
    calendar.add_appointment(Appointment(data['name'], data['location'], data['start_time'], data['end_time'])) # type: ignore
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)