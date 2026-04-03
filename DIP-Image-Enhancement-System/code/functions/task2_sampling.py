import cv2
import numpy as np
import matplotlib.pyplot as plt

def task2_sampling_quantization(img_gray):
    h, w = img_gray.shape
    scales = [0.25, 0.5, 1.0, 1.5, 2.0]
    bits = [8, 4, 2]
    fig, axes = plt.subplots(1, len(scales), figsize=(15, 3))
    for i, s in enumerate(scales):
        resized = cv2.resize(img_gray, (int(w*s), int(h*s)))
        back = cv2.resize(resized, (w, h))
        axes[i].imshow(back, cmap="gray")
        axes[i].set_title(f"Scale {s}x\n{int(w*s)}x{int(h*s)}")
        axes[i].axis("off")
    plt.suptitle("Task 2 - Sampling")
    plt.tight_layout()
    plt.savefig(r"C:\DIP-Image-Enhancement-System\results\task2_sampling.png", dpi=150)
    plt.show()
    fig, axes = plt.subplots(1, len(bits), figsize=(10, 3))
    for i, b in enumerate(bits):
        levels = 2**b
        quantized = (img_gray // (256 // levels)) * (256 // levels)
        axes[i].imshow(quantized, cmap="gray")
        axes[i].set_title(f"{b}-bit")
        axes[i].axis("off")
    plt.suptitle("Task 2 - Quantization")
    plt.tight_layout()
    plt.savefig(r"C:\DIP-Image-Enhancement-System\results\task2_quantization.png", dpi=150)
    plt.show()
    print("Scale | Width | Height | Quality")
    quality = ["Very Low","Low","Original","High","Very High"]
    for s, q in zip(scales, quality):
        print(f"{s}     {int(w*s)}    {int(h*s)}    {q}")
