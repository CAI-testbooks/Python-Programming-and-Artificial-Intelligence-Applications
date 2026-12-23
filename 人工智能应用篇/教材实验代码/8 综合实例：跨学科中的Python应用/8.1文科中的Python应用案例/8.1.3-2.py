# -*- coding: utf-8 -*-
"""缺失区域检测。P294–P296/PDF306–PDF308，代码行 1..70。"""

import numpy as np
from PIL import Image
from data.mural_paths import DATA, RESULTS, require_file, save_image


def predict_mask(image_path, weights_path):
    import torch
    from torchvision import transforms
    import segmentation_models_pytorch as smp

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = smp.Unet(encoder_name="resnet34", encoder_weights=None, classes=1, activation="sigmoid")
    checkpoint = torch.load(weights_path, map_location="cpu", weights_only=True)
    state_dict = checkpoint.get("state_dict", checkpoint)
    model.load_state_dict(state_dict, strict=True)
    model.to(device).eval()
    loader = transforms.Compose(
        [
            transforms.Resize((512, 512)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ]
    )
    with Image.open(image_path) as source:
        original = source.convert("RGB")
    image = loader(original).unsqueeze(0).to(device)
    with torch.inference_mode():
        probabilities = model(image)[0, 0].cpu().numpy()
    mask = Image.fromarray((probabilities > 0.5).astype(np.uint8) * 255)
    mask = mask.resize(original.size, Image.Resampling.NEAREST)
    return original, np.asarray(mask)


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    missing = [
        str(DATA / name)
        for name in ("original.jpg", "unet_mural.pth")
        if not (DATA / name).is_file()
    ]
    if missing:
        raise FileNotFoundError("缺少原图或壁画缺损分割的完整 U-Net 权重：" + "；".join(missing))
    original, mask = predict_mask(require_file("original.jpg"), require_file("unet_mural.pth"))
    save_image(RESULTS / "mask.png", mask)
    fig, axes = plt.subplots(1, 2)
    axes[0].imshow(original)
    axes[0].set_title("Original image")
    axes[1].imshow(mask, cmap="gray")
    axes[1].set_title("Predicted mask")
    for ax in axes:
        ax.axis("off")
    fig.savefig(RESULTS / "mask_comparison.png", bbox_inches="tight")
    print(f"输出目录：{RESULTS}")
    plt.show()
