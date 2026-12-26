"""Model loading, prediction and Grad-CAM."""
import numpy as np
import torch
from PIL import Image
from torch import nn
from torchvision import models, transforms

SIZE = 224
NORM = transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
EVAL_TF = transforms.Compose(
    [transforms.Resize((SIZE, SIZE)), transforms.ToTensor(), NORM])


def build_model(num_classes, pretrained=False):
    weights = models.MobileNet_V3_Small_Weights.DEFAULT if pretrained else None
    model = models.mobilenet_v3_small(weights=weights)
    model.classifier[3] = nn.Linear(model.classifier[3].in_features, num_classes)
    return model


def load_model(path="fieldsense.pt"):
    ckpt = torch.load(path, map_location="cpu", weights_only=True)
    model = build_model(len(ckpt["classes"]))
    model.load_state_dict(ckpt["state"])
    model.eval()
    return model, ckpt["classes"]


def predict_with_cam(model, image):
    """Return class probabilities and a heatmap overlay for the top class."""
    image = image.convert("RGB")
    x = EVAL_TF(image).unsqueeze(0)
    feats = model.features(x)
    feats.retain_grad()
    logits = model.classifier(torch.flatten(model.avgpool(feats), 1))
    probs = torch.softmax(logits, 1)[0]
    model.zero_grad()
    logits[0, probs.argmax()].backward()

    weights = feats.grad.mean(dim=(2, 3), keepdim=True)
    cam = torch.relu((weights * feats).sum(1))[0].detach().numpy()
    cam = cam / (cam.max() + 1e-8)
    heat = Image.fromarray((cam * 255).astype(np.uint8)).resize(image.size)
    heat = np.asarray(heat, dtype=np.float32)[..., None] / 255
    red = np.array([255, 0, 0], dtype=np.float32)
    base = np.asarray(image, dtype=np.float32)
    overlay = base * (1 - 0.5 * heat) + red * 0.5 * heat
    return probs.detach().numpy(), Image.fromarray(overlay.astype(np.uint8))
