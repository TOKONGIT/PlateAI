
"""
PlateAI - Computer Vision Engine

Identifies objects in images using a pretrained
ResNet-50 neural network.
"""

import torch
from torchvision.models import resnet50, ResNet50_Weights


def load_model():
    """Load the pretrained model and select a device."""

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    weights = ResNet50_Weights.DEFAULT
    model = resnet50(weights=weights).to(device)
    model.eval()

    return model, weights, device


def predict_image(image, model, weights, device):
    """Return the five highest-scoring image predictions."""

    preprocess = weights.transforms()

    image_tensor = preprocess(image.convert("RGB"))
    image_tensor = image_tensor.unsqueeze(0).to(device)

    with torch.inference_mode():
        output = model(image_tensor)
        probabilities = torch.softmax(output[0], dim=0)

    scores, indices = torch.topk(probabilities, 5)

    categories = weights.meta["categories"]
    predictions = []

    for score, index in zip(scores, indices):
        predictions.append({
            "label": categories[index.item()],
            "confidence": score.item()
        })

    return predictions
