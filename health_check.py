"""
Health Check Script
-------------------
Jalankan script ini sebelum test untuk memastikan aplikasi target dapat diakses.
Contoh penggunaan:
    python health_check.py
"""
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")


def health_check(url: str, timeout: int = 10) -> bool:
    """
    Memeriksa apakah aplikasi target dapat diakses.

    Returns:
        True  → aplikasi reachable (HTTP status < 500)
        False → aplikasi tidak dapat diakses
    """
    if not url:
        print("[FAIL] BASE_URL belum di-set di environment / file .env")
        return False

    try:
        response = requests.get(url, timeout=timeout)
        if response.status_code < 500:
            print(f"[OK] Application is reachable: {url}")
            print(f"     Status code : {response.status_code}")
            return True
        else:
            print(f"[FAIL] Server error — Status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"[FAIL] Cannot reach application: {e}")
        return False


if __name__ == "__main__":
    print("=" * 50)
    print("  HEALTH CHECK — Automation Testing")
    print("=" * 50)
    print(f"Target : {BASE_URL}")
    print("-" * 50)

    if not health_check(BASE_URL):
        print("\n[RESULT] Health check GAGAL. Hentikan pipeline / test.")
        sys.exit(1)

    print("\n[RESULT] Health check BERHASIL. Siap menjalankan test.")
    sys.exit(0)
