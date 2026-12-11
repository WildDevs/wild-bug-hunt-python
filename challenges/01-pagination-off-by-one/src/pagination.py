def paginate(items, page, page_size):
    safe_page = max(1, int(page) if page else 1)
    safe_size = max(1, int(page_size) if page_size else 10)
    start = (safe_page - 1) * safe_size
    end = start + safe_size - 1
    return items[start:end]
