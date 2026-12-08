def check_access(age):
    if isinstance(age, bool) or not isinstance(age, int):
        raise TypeError("Жаш бүтүн сан болушу керек")
    if age < 0:
        raise ValueError("Жаш терс болбошу керек")
    if age < 18:
        return "Доступ ограничен"
    return "Доступ разрешён"