from reader import *

def extract_external_ips(path):
    data = load_log_data(path)
    return [row[1] for row in data if not (row[1].startswith("192.168") or row[1].startswith("10."))]


