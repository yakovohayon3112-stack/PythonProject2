from reader import load_log_data
from reporter import *
from checks import *
path = '/Users/user/PycharmProjects/PythonProject2/log_project/network_traffic.log'
data = load_log_data(path)

print(filter_high_risk_ips(data))


