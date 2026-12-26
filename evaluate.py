"""Per-disease accuracy report. No retraining.

  python evaluate.py data                 # the held-out test split
  python evaluate.py field_photos --all   # every image (your own photos)

Folder names must match the training class folders.
"""
import argparse

import torch
from torch.utils.data import DataLoader, Subset
from torchvision import datasets

from advice import pretty
from model import EVAL_TF, load_model
from train import split


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    p.add_argument("--all", action="store_true")
    args = p.parse_args()

    model, classes = load_model()
    data = datasets.ImageFolder(args.folder, EVAL_TF)
    unknown = set(data.classes) - set(classes)
    if unknown:
        raise SystemExit(f"Unknown folder names: {sorted(unknown)}")
    index = list(range(len(data))) if args.all else split(data.targets)[2]

    right = {c: 0 for c in data.classes}
    total = {c: 0 for c in data.classes}
    with torch.no_grad():
        for x, y in DataLoader(Subset(data, index), batch_size=64):
            for pred, label in zip(model(x).argmax(1).tolist(), y.tolist()):
                name = data.classes[label]
                total[name] += 1
                right[name] += classes[pred] == name

    lines = [f"{pretty(c)}: {right[c]}/{total[c]} = {right[c] / total[c]:.1%}"
             for c in data.classes if total[c]]
    n = sum(total.values())
    lines.append(f"Overall: {sum(right.values())}/{n} = {sum(right.values()) / n:.1%}")
    print("\n".join(lines))
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
