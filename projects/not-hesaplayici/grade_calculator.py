#!/usr/bin/env python3
"""Puanlardan ortalama ve harf notu hesaplar."""

from __future__ import annotations

import argparse


def letter_grade(score: float) -> str:
    if score >= 90:
        return "AA"
    if score >= 85:
        return "BA"
    if score >= 80:
        return "BB"
    if score >= 75:
        return "CB"
    if score >= 70:
        return "CC"
    if score >= 60:
        return "DC"
    if score >= 50:
        return "DD"
    return "FF"


def weighted_average(midterm: float, final: float, quiz: float = 0) -> float:
    return round(midterm * 0.4 + final * 0.5 + quiz * 0.1, 2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Not Hesaplayıcı")
    parser.add_argument("vize", type=float)
    parser.add_argument("final", type=float)
    parser.add_argument("--quiz", type=float, default=0)
    args = parser.parse_args()

    average = weighted_average(args.vize, args.final, args.quiz)
    print(f"Ortalama: {average}")
    print(f"Harf notu: {letter_grade(average)}")


if __name__ == "__main__":
    main()
