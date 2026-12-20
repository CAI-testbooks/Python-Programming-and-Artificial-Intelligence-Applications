def extract_user_info(data, required_fields, default_values=None, format_output=True):
    """
    从JSON对象中提取用户信息，验证必填字段，
    并在需要时返回格式化后的数据
    """
    if not isinstance(data, dict):
        raise ValueError("Expected data to be a dictionary")

    user_info = {}
    for field in required_fields:
        if field in data:
            user_info[field] = data[field]
        elif default_values and field in default_values:
            user_info[field] = default_values[field]
        else:
            raise KeyError(f"Missing required field: {field}")

    if format_output:
        user_info = {k: str(v).title() for k, v in user_info.items()}

    return user_info
