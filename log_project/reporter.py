from reader import *

#
# def is_night_time(time_str):
#     hour = int(time_str.split(':')[0])
#     return 0 <= hour < 6
#
# def find_night_activity(log_data):
#     return [row[2] for row in log_data if is_night_time(row[1])]
#
#












def is_night_time(time_str):
    # כאן אנחנו מוודאים שאנחנו לוקחים רק את השעה לפני הנקודתיים
    # split(':') יחתוך את "14:19:00" ל-["14", "19", "00"]
    hour = int(time_str.split(':')[0])
    return 0 <= hour < 6

def find_night_activity(log_data):
    # חשוב: row[1] זה הזמן, row[2] זה ה-IP
    # אנחנו שולחים את הזמן לבדיקה, ומחזירים את ה-IP לרשימה
    return [row[2] for row in log_data if is_night_time(row[1])]