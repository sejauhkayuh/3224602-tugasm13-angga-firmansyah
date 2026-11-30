"""
Shared fixtures untuk automation testing.
"""
import os
import pytest
from dotenv import load_dotenv

# Load environment variables dari file .env (jika ada)
load_dotenv()


@pytest.fixture(scope="session")
def base_url():
    """Base URL aplikasi yang diuji."""
    return os.getenv("BASE_URL", "https://example.com")


@pytest.fixture(scope="session")
def test_user():
    """Username / email untuk login uji."""
    return os.getenv("TEST_USER", "testuser@example.com")


@pytest.fixture(scope="session")
def test_pass():
    """Password untuk login uji."""
    return os.getenv("TEST_PASS", "password")


@pytest.fixture(scope="session")
def browser_name():
    """Nama browser yang digunakan."""
    return os.getenv("BROWSER", "chrome").lower()


@pytest.fixture(scope="session")
def headless():
    """Apakah browser dijalankan dalam mode headless."""
    return os.getenv("HEADLESS", "true").lower() == "true"
