from collections.abc import Iterator

import pytest
from psycopg_pool import ConnectionPool

DATABASE_URL = "postgresql://ramal:ramal@localhost:5432/ramal"


@pytest.fixture(scope="module")
def pool() -> Iterator[ConnectionPool]:
    with ConnectionPool(DATABASE_URL, min_size=1, open=False) as pool:
        yield pool
