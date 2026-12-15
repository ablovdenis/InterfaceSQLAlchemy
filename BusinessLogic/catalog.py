from BusinessLogic.errors import to_business_error
from Exceptions.Infrastructure.DataBase.errors import DataBaseError
from Infrastructure.DataBase.Repositories import catalog as repository
from Schems.catalog import Boss, BossFilter, Document, ItemSearch, Name, SetSearch


async def items(f: ItemSearch) -> list[Document]:
    try:
        return await repository.items(f)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def armor_sets(f: SetSearch) -> list[Document]:
    try:
        return await repository.armor_sets(f)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def bosses(f: BossFilter) -> list[Boss]:
    try:
        return await repository.bosses(f)
    except DataBaseError as error:
        raise to_business_error(error) from error


async def names(view: str, name: str | None) -> list[Name]:
    try:
        return await repository.names(view, name)
    except DataBaseError as error:
        raise to_business_error(error) from error
