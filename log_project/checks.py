from reader import *

def extract_external_ips(log_data):
    return [row[1] for row in log_data if not (row[1].startswith("192.168") or row[1].startswith("10."))]


def port_is_sensitive(log_data):
    return [row[1] for row in log_data if row[3] in ('22','23','3389')]
# print(port_is_sensitive())


def bit_filtering(log_data):
    return [row[1] for row in log_data if int(row[5]) > 5000]
# print(bit_filtering())



def invalid_addresses(log_data):
    return [f"{row[1]}: LARGE" if int(row[5]) > 5000 else f"{row[1]}: NORMAL" for row in log_data]
# print(invalid_addresses())



def count_ip_occurrences(log_data):
    all_ips = [row[1] for row in log_data]
    return {ip: all_ips.count(ip) for ip in set(all_ips)}



def map_port_to_protocol(log_data):
    return {row[5]: row[4] for row in log_data}


def activity_night(log_data):
    return [line[1] for line in log_data if((line[0].split())[1].split(":"))[0] in ("00","01","02","03","04","05")]


def analyze_ip_suspicions(log_data):
    external = extract_external_ips(log_data)
    sensitive = port_is_sensitive(log_data)
    large = bit_filtering(log_data)
    night = activity_night(log_data)
    all_ips = set(line[1] for line in log_data)
    return {
        ip: [
            label for label, ip_list in [
                ("EXTERNAL_IP", external),
                ("SENSITIVE_PORT", sensitive),
                ("LARGE_PACKET", large),
                ("NIGHT_ACTIVITY", night)
            ] if ip in ip_list
        ]
        for ip in all_ips if any(ip in lst for lst in [external, sensitive, large, night])
    }


def filter_high_risk_ips(log_data):
    full_analysis = analyze_ip_suspicions(log_data)
    return {
        ip: labels
        for ip, labels in full_analysis.items()
        if len(labels) >= 2
    }





