sample_data = []

def get_sample_from_repo(id: int):
    return {"id": id}


def create_sample_in_repo(data):
    sample_data.append(data)
    return data