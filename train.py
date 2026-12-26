"""Train the tomato leaf classifier.

Usage: python train.py DATA_DIR
DATA_DIR holds one folder of images per class.
"""
import argparse
import random

import torch
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms

from model import EVAL_TF, NORM, SIZE, build_model

TRAIN_TF = transforms.Compose([
    transforms.RandomResizedCrop(SIZE, scale=(0.7, 1.0)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomRotation(20),
    transforms.ColorJitter(0.3, 0.3, 0.2),
    transforms.ToTensor(),
    NORM,
])


def split(targets, seed=42):
    """70/15/15 split, done separately for each class."""
    rng = random.Random(seed)
    parts = ([], [], [])
    for c in sorted(set(targets)):
        idx = [i for i, t in enumerate(targets) if t == c]
        rng.shuffle(idx)
        a, b = int(0.7 * len(idx)), int(0.85 * len(idx))
        for part, chunk in zip(parts, (idx[:a], idx[a:b], idx[b:])):
            part.extend(chunk)
    return parts


def accuracy(model, loader, device):
    model.eval()
    right = total = 0
    with torch.no_grad():
        for x, y in loader:
            right += (model(x.to(device)).argmax(1).cpu() == y).sum().item()
            total += len(y)
    return right / total


def main():
    p = argparse.ArgumentParser()
    p.add_argument("data_dir")
    p.add_argument("--epochs", type=int, default=5)
    p.add_argument("--no-pretrained", action="store_true")
    args = p.parse_args()
    torch.manual_seed(42)
    device = "cuda" if torch.cuda.is_available() else "cpu"

    train_data = datasets.ImageFolder(args.data_dir, TRAIN_TF)
    eval_data = datasets.ImageFolder(args.data_dir, EVAL_TF)
    tr, va, te = split(train_data.targets)
    train_dl = DataLoader(Subset(train_data, tr), batch_size=32, shuffle=True)
    val_dl = DataLoader(Subset(eval_data, va), batch_size=64)
    test_dl = DataLoader(Subset(eval_data, te), batch_size=64)

    model = build_model(len(train_data.classes), not args.no_pretrained).to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=3e-4)
    loss_fn = torch.nn.CrossEntropyLoss()
    best = -1.0
    for epoch in range(args.epochs):
        model.train()
        for x, y in train_dl:
            opt.zero_grad()
            loss_fn(model(x.to(device)), y.to(device)).backward()
            opt.step()
        acc = accuracy(model, val_dl, device)
        print(f"epoch {epoch + 1}: validation accuracy {acc:.3f}")
        if acc > best:
            best = acc
            torch.save({"classes": train_data.classes,
                        "state": model.state_dict()}, "fieldsense.pt")

    model.load_state_dict(
        torch.load("fieldsense.pt", weights_only=True)["state"])
    print(f"test accuracy: {accuracy(model, test_dl, device):.3f}")


if __name__ == "__main__":
    main()
