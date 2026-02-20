#!/usr/bin/env python3
"""EN-TR: Tiny terminal adventure game with branching choices."""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class Scene:
    id: str
    text_tr: str
    text_en: str


SCENES = {
    "start": Scene(
        "start",
        "Karanlık bir mağaranın girişindesin. Sol tünelden ses geliyor, sağ tünel sessiz.",
        "You are at the entrance of a dark cave. Left tunnel has noise, right tunnel is silent.",
    ),
    "left": Scene(
        "left",
        "Sol tünelde dost bir robot buldun. Sana enerji hücresi verdi.",
        "You found a friendly robot in the left tunnel. It gives you an energy cell.",
    ),
    "right": Scene(
        "right",
        "Sağ tünelde eski bir kapı var. Enerji hücresi ile açılabilir.",
        "There is an old gate in the right tunnel. It can be opened with an energy cell.",
    ),
}


def play(path: str, lang: str = "tr") -> str:
    path_steps = [step.strip().lower() for step in path.split(",") if step.strip()]
    inventory: set[str] = set()
    logs: list[str] = []

    def say(scene: Scene) -> None:
        logs.append(scene.text_tr if lang == "tr" else scene.text_en)

    say(SCENES["start"])

    for step in path_steps:
        if step == "left":
            say(SCENES["left"])
            inventory.add("energy_cell")
        elif step == "right":
            say(SCENES["right"])
            if "energy_cell" in inventory:
                logs.append("Kapı açıldı! Kazandın. 🏆" if lang == "tr" else "Gate unlocked! You win. 🏆")
                return "\n".join(logs)
            logs.append(
                "Enerji hücresi yok. Önce sol tünele gitmelisin." if lang == "tr" else "No energy cell. Go left first."
            )
        else:
            logs.append("Geçersiz adım." if lang == "tr" else "Invalid step.")

    logs.append("Macera tamamlanmadı." if lang == "tr" else "Adventure not completed.")
    return "\n".join(logs)


def main() -> None:
    parser = argparse.ArgumentParser(description="EN-TR terminal adventure game")
    parser.add_argument("--path", default="left,right", help="Comma-separated steps, e.g. left,right")
    parser.add_argument("--lang", choices=["tr", "en"], default="tr")
    args = parser.parse_args()
    print(play(args.path, args.lang))


if __name__ == "__main__":
    main()
