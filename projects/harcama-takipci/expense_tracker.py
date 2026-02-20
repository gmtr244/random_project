#!/usr/bin/env python3
"""Basit bir harcama takip aracı."""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).with_name("harcamalar.json")


def load_expenses() -> list[dict[str, Any]]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_expenses(expenses: list[dict[str, Any]]) -> None:
    DATA_FILE.write_text(json.dumps(expenses, ensure_ascii=False, indent=2), encoding="utf-8")


def add_expense(amount: float, category: str, note: str) -> dict[str, Any]:
    expenses = load_expenses()
    entry = {
        "id": len(expenses) + 1,
        "tutar": round(amount, 2),
        "kategori": category,
        "not": note,
        "tarih": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    expenses.append(entry)
    save_expenses(expenses)
    return entry


def summary() -> dict[str, Any]:
    expenses = load_expenses()
    total = round(sum(item["tutar"] for item in expenses), 2)
    by_category: dict[str, float] = {}
    for item in expenses:
        by_category[item["kategori"]] = round(by_category.get(item["kategori"], 0.0) + item["tutar"], 2)
    return {"adet": len(expenses), "toplam": total, "kategoriler": by_category}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Harcama Takipçi")
    sub = parser.add_subparsers(dest="command", required=True)

    add_cmd = sub.add_parser("ekle", help="Yeni harcama ekle")
    add_cmd.add_argument("tutar", type=float)
    add_cmd.add_argument("kategori")
    add_cmd.add_argument("aciklama", nargs="?", default="")

    sub.add_parser("ozet", help="Harcama özetini göster")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "ekle":
        item = add_expense(args.tutar, args.kategori, args.aciklama)
        print(f"Harcama eklendi: #{item['id']} {item['kategori']} - {item['tutar']} TL")
        return

    data = summary()
    print(f"Toplam harcama: {data['toplam']} TL ({data['adet']} kayıt)")
    if not data["kategoriler"]:
        print("Henüz harcama yok.")
    for category, amount in data["kategoriler"].items():
        print(f"- {category}: {amount} TL")


if __name__ == "__main__":
    main()
