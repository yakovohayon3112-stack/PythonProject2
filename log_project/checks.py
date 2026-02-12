from reader import *

def extract_external_ips(path):
    data = load_log_data(path)
    return [row[1] for row in data if not (row[1].startswith("192.168") or row[1].startswith("10."))]


def port_is_sensitive(path):
    data = load_log_data(path)
    return [row[3] for row in data if row[3] in ('22','23','3389')]
# print(port_is_sensitive())


def bit_filtering(path):
    data = load_log_data(path)
    return [row[5] for row in data if int(row[5]) > 5000]
# print(bit_filtering())



def invalid_addresses(path):
    data = load_log_data(path)
    return [f"{row[1]}: LARGE" if int(row[5]) > 5000 else f"{row[1]}: NORMAL" for row in data]
# print(invalid_addresses())