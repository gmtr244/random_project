#!/usr/bin/env python3
"""Rastgele güçlü şifre üreten CLI araç."""

from __future__ import annotations

import argparse
import secrets
import string


ALPHABET = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"


def generate_password(length: int, include_symbols: bool = True) -> str:
    if length < 6:
        raise ValueError("Şifre uzunluğu en az 6 olmalı")

    chars = string.ascii_letters + string.digits
    if include_symbols:
        chars += "!@#$%^&*()-_=+"

    return "".join(secrets.choice(chars) for _ in range(length))


def estimate_strength(password: str) -> str:
    score = 0
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in ALPHABET and not c.isalnum() for c in password):
        score += 1
    if len(password) >= 12:
        score += 1

    if score <= 2:
        return "zayıf"
    if score <= 4:
        return "orta"
    return "güçlü"


def main() -> None:
    parser = argparse.ArgumentParser(description="Şifre Üretici")
    parser.add_argument("uzunluk", type=int, help="Üretilecek şifre uzunluğu")
    parser.add_argument("--sembolsuz", action="store_true", help="Sembol kullanma")
    args = parser.parse_args()

    password = generate_password(args.uzunluk, include_symbols=not args.sembolsuz)
    print(f"Şifre: {password}")
    print(f"Güç seviyesi: {estimate_strength(password)}")


if __name__ == "__main__":
    main()
