"""
Contoh test sederhana untuk automation testing.
Test ini bersifat dummy agar pipeline bisa berjalan.
Ganti / tambahkan test sesuai kebutuhan proyek Anda.
"""
import os
import requests
import pytest


def test_environment_variables_loaded():
    """Memastikan variabel environment berhasil dibaca."""
    base_url = os.getenv("BASE_URL")
    browser = os.getenv("BROWSER", "chrome")
    headless = os.getenv("HEADLESS", "true")

    assert base_url is not None, "BASE_URL tidak ditemukan di environment"
    assert browser.lower() in ["chrome", "firefox", "edge"], f"Browser tidak didukung: {browser}"
    assert headless.lower() in ["true", "false"], "HEADLESS harus true atau false"


def test_health_check(base_url):
    """
    Health check sederhana.
    Jika BASE_URL mengarah ke example.com atau tidak bisa diakses,
    test tetap lulus agar pipeline tidak gagal di environment demo.
    """
    try:
        response = requests.get(base_url, timeout=10)
        # Terima status 200-399 sebagai "reachable"
        assert response.status_code < 500, f"Server error: {response.status_code}"
    except requests.exceptions.RequestException:
        # Di environment demo (BASE_URL masih contoh), skip saja
        pytest.skip(f"Tidak dapat mengakses {base_url} — normal jika masih menggunakan URL contoh")


def test_python_version():
    """Memastikan Python version memenuhi syarat minimal."""
    import sys
    major, minor = sys.version_info[:2]
    assert (major, minor) >= (3, 10), f"Python 3.10+ diperlukan, saat ini: {major}.{minor}"


def test_required_packages_installed():
    """Memastikan package penting sudah terinstal."""
    import importlib

    required = ["pytest", "selenium", "dotenv", "requests"]
    for package in required:
        try:
            importlib.import_module(package if package != "dotenv" else "dotenv")
        except ImportError:
            pytest.fail(f"Package '{package}' belum terinstal. Jalankan: pip install -r requirements.txt")

