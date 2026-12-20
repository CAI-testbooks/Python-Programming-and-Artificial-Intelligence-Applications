def extract_user_info(data, required_fields, default_values=None, format_output=True):
    """
    从JSON对象中提取用户信息，验证必填字段，并在需要时返回格式化后的数据

    参数：
    - data（字典）：包含用户数据的类JSON字典
    - required_fields（列表）：必须在用户数据中提供的字段列表
    - default_values（字典，可选）：如果'data'中缺少某些字段，提供这些字段的默认值
    - format_output（布尔型，可选）：如果为True，将输出字符串格式化为首字母大写。默认为True

    返回：
    - dict：包含提取和格式化后的用户信息的字典

    抛出异常：
    - ValueError：如果'data'不是一个字典
    - KeyError：如果'data'中缺少必填字段且没有提供默认值
    """
