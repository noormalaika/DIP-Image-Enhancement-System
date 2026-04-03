import cv2
import numpy as np
import matplotlib.pyplot as plt

def task4_intensity_transforms(img_gray):
    img = img_gray.astype(np.float64) / 255.0
    negative = 1.0 - img
    c = 1 / np.log(1 + np.max(img))
    log_img = c * np.log(1 + img)
    gamma_05 = np.power(img, 0.5)
    gamma_15 = np.power(img, 1.5)
    results = [img, negative, log_img, gamma_05, gamma_15]
    titles = ["Original","Negative","Log","Gamma 0.5","Gamma 1.5"]
    fig, axes = plt.subplots(1, 5, figsize=(18, 3))
    for ax, im, title in zip(axes, results, titles):
        ax.imshow(im, cmap="gray", vmin=0, vmax=1)
        ax.set_title(title, fontsize=9); ax.axis("off")
    plt.suptitle("Task 4 - Intensity Transformations")
    plt.tight_layout()
    plt.savefig(r"C:\DIP-Image-Enhancement-System\results\task4_intensity.png", dpi=150)
    plt.show()
    print("Best for Brightening  -> Gamma 0.5")
    print("Best for Highlighting -> Log Transform")
    return (log_img * 255).astype(np.uint8)
