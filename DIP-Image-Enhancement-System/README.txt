README.mdMarkdown# Smart Image Enhancement & Analysis System 📸
**Digital Image Processing (Lab 06) - Final Project**

## 📌 Project Overview
This project is a comprehensive Image Processing pipeline developed in Python using OpenCV and Matplotlib. It automates the analysis and enhancement of low-quality images through a series of modular phases, integrating fundamental concepts from basic acquisition to advanced contrast stretching.

## 🛠️ Features & Pipeline
The system is divided into 6 distinct tasks:
1.  **Image Basics:** Loading, RGB-to-Grayscale conversion, and metadata reporting.
2.  **Sampling & Quantization:** Analyzing the impact of resolution scaling and bit-depth reduction.
3.  **Geometric Transforms:** Performing rotations, translations, and shearing with inverse restoration.
4.  **Intensity Transforms:** Applying Negative, Log, and Gamma corrections.
5.  **Histogram Processing:** Global contrast enhancement using Histogram Equalization.
6.  **Final Pipeline:** A combined "Smart Enhancement" function for production-ready results.

## 📂 Folder Structure
```text
DIP-Image-Enhancement-System/
├── code/
│   ├── main.py                # Master script (The entry point)
│   └── functions/             # Modular task scripts (Lab 01 - 06)
├── images/
│   ├── input/                 # Place raw images here
│   └── output/                # Final enhanced images saved here
├── results/                   # Analytical plots and comparison charts
└── README.md                  # Documentation
🚀 Getting StartedPrerequisitesInstall the required Python libraries using pip:Bashpip install opencv-python matplotlib numpy
How to UsePlace your test image inside the images/input/ folder.Navigate to the code/ folder in your terminal.Run the master script:Bashpython main.py
Interaction: Plot windows will appear for each task. Close each window to proceed to the next phase.All analytical charts are automatically saved in the results/ directory.📈 Key Technical InsightsGamma Correction: $\gamma = 0.5$ provides the most natural luminance boost for dark images.Log Transformation: Superior for expanding dynamic range and revealing hidden shadow details.Histogram Equalization: The most effective method for automatic global contrast distribution.👤 AuthorName: Noor MalaikaRegistration ID: 235129Instructor: Sir Ghulam AliInstitution: Air University AeroSpace & Aviation Campus Kamra