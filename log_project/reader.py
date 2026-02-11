def load_log_data(file_path):
    with open(file_path, mode='r', encoding='utf-8') as file:
        return [line.strip().split(',') for line in file]
# print(load_log_data())
