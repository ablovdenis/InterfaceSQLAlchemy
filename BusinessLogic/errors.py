from Exceptions.BusinessLogic.errors import BusinessError, Kind
from Exceptions.Infrastructure.DataBase.errors import DataBaseError

CODES: dict[str, tuple[Kind, str]] = {
    "23505": ("rule", "Такая запись уже есть"),
    "23514": ("invalid", "Недопустимое значение"),
    "23502": ("invalid", "Не заполнено обязательное поле"),
    "23503": ("rule", "Запись связана с другими данными"),
    "23001": ("rule", "Запись связана с другими данными"),
    "40001": ("rule", "Конфликт одновременных действий, повторите"),
    "40P01": ("rule", "Конфликт одновременных действий, повторите"),
}


def to_business_error(error: DataBaseError) -> BusinessError:
    if error.code == "TR001":
        return BusinessError("not_found", error.message)
    if error.code == "TR002":
        return BusinessError("rule", error.message)
    kind, message = CODES.get(error.code, ("internal", "Ошибка базы данных"))
    return BusinessError(kind, message)
