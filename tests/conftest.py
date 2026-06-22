import os
from pathlib import Path


TEST_DB_PATH = "test_freelance_invoice.db"

os.environ["DB_PATH"] = TEST_DB_PATH


def pytest_sessionstart(session):
    db_file = Path(TEST_DB_PATH)

    if db_file.exists():
        db_file.unlink()


def pytest_sessionfinish(session, exitstatus):
    db_file = Path(TEST_DB_PATH)

    if db_file.exists():
        db_file.unlink()




