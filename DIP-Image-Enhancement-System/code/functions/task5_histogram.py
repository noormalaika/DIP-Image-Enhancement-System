import cv2
import numpy as np
import matplotlib.pyplot as plt

def task5_histogram_processing(img_gray):
    equalized = cv2.equalizeHist(img_gray)
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    axes[0,0].imshow(img_gray,  cmap="gray"); axes[0,0].set_title("Original");  axes[0,0].axis("off")
    axes[0,1].imshow(equalized, cmap="gray"); axes[0,1].set_title("Equalized"); axes[0,1].axis("off")
    axes[1,0].hist(img_gray.ravel(),  256, [0,256], color="steelblue")
    axes[1,0].set_title("Histogram - Original")
    axes[1,1].hist(equalized.ravel(), 256, [0,256], color="coral")
    axes[1,1].set_title("Histogram - Equalized")
    plt.suptitle("Task 5 - Histogram Processing")
    plt.tight_layout()
    plt.savefig(r"C:\DIP-Image-Enhancement-System\results\task5_histogram.png", dpi=150)
    plt.show()
    return equalized
