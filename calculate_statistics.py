"""Учебный пример для практической работы № 5."""

def calculate_statistics(values):
    """Возвращает количество, сумму и среднее значение."""
    if not values:
        raise ValueError("Список значений не должен быть пустым")
    return {
        "count": len(values),
        "total": sum(values),
        "average": sum(values) / len(values),
    }


if __name__ == "__main__":
    sample = [4, 8, 15, 16, 23, 42]
    print(calculate_statistics(sample))
