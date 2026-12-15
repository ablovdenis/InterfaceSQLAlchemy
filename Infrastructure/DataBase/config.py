from sqlalchemy.ext.asyncio import (create_async_engine,
                                    async_sessionmaker)

from settings import settings as sett


engine = create_async_engine(sett.get_db_url())

AsyncSessionFabric = async_sessionmaker(bind=engine, expire_on_commit=False)
