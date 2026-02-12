from reader import *

def extract_external_ips(log_data):
    return [row[1] for row in log_data if not (row[1].startswith("192.168") or row[1].startswith("10."))]


def port_is_sensitive(log_data):
    return [row[3] for row in log_data if row[3] in ('22','23','3389')]
# print(port_is_sensitive())


def bit_filtering(log_data):
    return [row[5] for row in log_data if int(row[5]) > 5000]
# print(bit_filtering())



def invalid_addresses(log_data):
    return [f"{row[1]}: LARGE" if int(row[5]) > 5000 else f"{row[1]}: NORMAL" for row in log_data]
# print(invalid_addresses())



def count_ip_occurrences(log_data):
    all_ips = [row[2] for row in log_data]
    return {ip: all_ips.count(ip) for ip in set(all_ips)}

