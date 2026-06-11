def paginate(data, page: int = 1, size: int = 10):
    start = (page - 1) * size
    end = start + size
    return data[start:end]