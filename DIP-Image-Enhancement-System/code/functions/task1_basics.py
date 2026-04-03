import cv2
import numpy as np
import matplotlib.pyplot as plt

def task1_image_basics(image_path):
    img_rgb = cv2.imread(image_path)
    img_rgb = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2RGB)
    img_gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    print("=== Image Report ===")
    print(f"Resolution : {img_rgb.shape[1]} x {img_rgb.shape[0]} pixels")
    print(f"Channels   : {img_rgb.shape[2]}")
    print(f"Data type  : {img_rgb.dtype}")
    print(f"Pixel matrix (top-left 5x5):\n{img_gray[:5, :5]}")
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].imshow(img_rgb);               axes[0].set_title("Original (RGB)"); axes[0].axis("off")
    axes[1].imshow(img_gray, cmap="gray"); axes[1].set_title("Grayscale");      axes[1].axis("off")
    plt.suptitle("Task 1 - Image Basics")
    plt.tight_layout()
    plt.savefig(r"C:\DIP-Image-Enhancement-System\results\task1_output.png", dpi=150)
    plt.show()
    return img_gray
