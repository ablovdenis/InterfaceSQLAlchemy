import logging
from pathlib import Path
from sqlalchemy.ext.asyncio import (create_async_engine,
                                    async_sessionmaker)

from settings import settings as sett


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(Path(__file__).parent / 'log_DB.log', mode='w')
    ]
)
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)

engine = create_async_engine(sett.get_db_url())


AsyncSessionFabric = async_sessionmaker(bind=engine, expire_on_commit=False)