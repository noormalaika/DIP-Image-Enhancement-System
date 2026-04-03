import cv2
import numpy as np
import matplotlib.pyplot as plt

def task3_geometric_transforms(img_gray):
    h, w = img_gray.shape
    cx, cy = w // 2, h // 2
    angles = [30, 45, 60, 90, 120, 150, 180]
    fig, axes = plt.subplots(1, len(angles), figsize=(20, 3))
    for i, angle in enumerate(angles):
        M = cv2.getRotationMatrix2D((cx, cy), angle, 1.0)
        rotated = cv2.warpAffine(img_gray, M, (w, h))
        axes[i].imshow(rotated, cmap="gray")
        axes[i].set_title(f"{angle} deg")
        axes[i].axis("off")
    plt.suptitle("Task 3 - Rotations")
    plt.tight_layout()
    plt.savefig(r"C:\DIP-Image-Enhancement-System\results\task3_rotations.png", dpi=150)
    plt.show()
    M_trans = np.float32([[1, 0, 50], [0, 1, 30]])
    translated = cv2.warpAffine(img_gray, M_trans, (w, h))
    M_shear = np.float32([[1, 0.3, 0], [0, 1, 0]])
    sheared = cv2.warpAffine(img_gray, M_shear, (w, h))
    M_fwd = cv2.getRotationMatrix2D((cx, cy), 45, 1.0)
    rot45 = cv2.warpAffine(img_gray, M_fwd, (w, h))
    M_inv = cv2.getRotationMatrix2D((cx, cy), -45, 1.0)
    restored = cv2.warpAffine(rot45, M_inv, (w, h))
    fig, axes = plt.subplots(1, 4, figsize=(14, 4))
    for ax, im, t in zip(axes, [img_gray, translated, sheared, restored],
                         ["Original","Translated","Sheared","Restored"]):
        ax.imshow(im, cmap="gray"); ax.set_title(t); ax.axis("off")
    plt.suptitle("Task 3 - Transforms")
    plt.tight_layout()
    plt.savefig(r"C:\DIP-Image-Enhancement-System\results\task3_transforms.png", dpi=150)
    plt.show()
