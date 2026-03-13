import json
def load_expenses(file_path):
    try:
        with open(file_path, "r") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except Exception:
        return []

def save_expenses(file_path, data):
    with open(file_path, "w") as file:
        json.dump(data, file)

