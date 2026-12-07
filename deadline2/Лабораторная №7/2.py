def build_user_profile(user_id: int, **kwargs) -> dict:
    """Создает словарь с данными пользователя, объединяя ID и дополнительные поля.

    Args:
        user_id: Уникальный идентификатор пользователя.
        **kwargs: Дополнительные характеристики пользователя в формате ключ=значение.

    Returns:
        Словарь, содержащий user_id и все переданные именованные параметры.
    """
    return {"user_id": user_id, **kwargs}

user_data = build_user_profile(205, name="Дмитрий", city="Томск", role="student")
print(user_data)
