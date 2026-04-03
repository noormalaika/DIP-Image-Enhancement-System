import cv2
import numpy as np
import matplotlib.pyplot as plt

def process_image(input_image_path, output_path=r"C:\DIP-Image-Enhancement-System\images\output\enhanced.jpg"):
    img = cv2.imread(input_image_path)
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img_f = img_gray.astype(np.float64) / 255.0
    c = 1 / np.log(1 + np.max(img_f))
    log_img = (c * np.log(1 + img_f) * 255).astype(np.uint8)
    gamma = (np.power(log_img / 255.0, 0.5) * 255).astype(np.uint8)
    enhanced = cv2.equalizeHist(gamma)
    cv2.imwrite(output_path, enhanced)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].imshow(img_gray,  cmap="gray"); axes[0].set_title("Original"); axes[0].axis("off")
    axes[1].imshow(enhanced,  cmap="gray"); axes[1].set_title("Enhanced"); axes[1].axis("off")
    plt.suptitle("Task 6 - Final Enhanced Output")
    plt.tight_layout()
    plt.savefig(r"C:\DIP-Image-Enhancement-System\results\task6_final.png", dpi=150)
    plt.show()
    print(f"Enhanced image saved to: {output_path}")
    return enhanced
