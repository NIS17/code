# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# import os

# # ============================================================
# # 🔷 1. EDGE DETECTION (CANNY + SOBEL)
# # ============================================================

# import cv2
# import numpy as np
# import sys

# image = cv2.imread(r"C:\Users\YourName\sample.jpg")

# if image is None:
#     print("Image not found!")
#     sys.exit()

# gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# blurred = cv2.GaussianBlur(gray, (5, 5), 0)

# edges_canny = cv2.Canny(blurred, 100, 200)

# sobelx = cv2.Sobel(blurred, cv2.CV_64F, 1, 0, ksize=5)
# sobely = cv2.Sobel(blurred, cv2.CV_64F, 0, 1, ksize=5)

# edges_sobel = cv2.magnitude(sobelx, sobely)
# edges_sobel = cv2.convertScaleAbs(edges_sobel)

# cv2.imshow("Original", image)
# cv2.imshow("Canny", edges_canny)
# cv2.imshow("Sobel", edges_sobel)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # DESCRIPTION: This section implements Canny and Sobel operators to detect boundaries within an image. 
# # Canny uses a multi-stage algorithm for noise reduction and edge localization, while Sobel calculates 
# # the image gradient using discrete differentiation.
# # INFERENCE: Canny provides cleaner, thinner edges due to non-maximum suppression, whereas Sobel 
# # highlights intensity transitions more broadly, making it useful for gradient analysis.

# # ============================================================
# # 🔷 2. GRABCUT
# # ============================================================
# import cv2
# import numpy as np

# image = cv2.imread(r'd:\path\sampletiger.jpg')

# if image is None:
#     print("Image not found!")
#     exit()

# mask = np.zeros(image.shape[:2], np.uint8)
# bgdModel = np.zeros((1,65), np.float64)
# fgdModel = np.zeros((1,65), np.float64)

# rect = (50, 50, image.shape[1]-100, image.shape[0]-100)

# cv2.grabCut(image, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

# mask2 = np.where((mask==2)|(mask==0), 0, 1).astype('uint8')
# segmented = cv2.bitwise_and(image, image, mask=mask2)

# cv2.imshow("Segmented", segmented)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # DESCRIPTION: GrabCut is an iterative image segmentation method based on graph cuts. 
# # It extracts a foreground object from its background using a user-defined bounding box.
# # INFERENCE: It is highly effective for foreground extraction where there is a clear distinction 
# # in color distribution between the object and the background.

# # ============================================================
# # 🔷 3. MORPHOLOGY
# # ============================================================
# import cv2
# import numpy as np
# import matplotlib.pyplot as plt

# img = cv2.imread(r'C:\Users\path\binaryimage.jpg', 0)

# if img is None:
#     print("Image not found!")
#     exit()

# _, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# kernel = np.ones((5,5), np.uint8)

# erosion = cv2.erode(binary, kernel, 1)
# dilation = cv2.dilate(binary, kernel, 1)
# opening = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
# closing = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

# titles = ['Original', 'Erosion', 'Dilation', 'Opening', 'Closing']
# images = [binary, erosion, dilation, opening, closing]

# for i in range(5):
#     plt.subplot(2,3,i+1)
#     plt.imshow(images[i], cmap='gray')
#     plt.title(titles[i])
#     plt.axis('off')

# plt.tight_layout()
# plt.show()

# # DESCRIPTION: Morphological operations (Erosion, Dilation, Opening, Closing) process images 
# # based on shapes using a structural element (kernel). 
# # INFERENCE: Opening is ideal for removing small noise (salt), while Closing is useful for 
# # filling small holes (pepper) in foreground objects.

# # ============================================================
# # 🔷 4. INTENSITY TRANSFORM
# # ============================================================
# import cv2
# import numpy as np
# import matplotlib.pyplot as plt

# img = cv2.imread(r'D:\path\inputtiger.jpg', cv2.IMREAD_GRAYSCALE)

# if img is None:
#     print("Image not found!")
#     exit()

# negative = 255 - img

# img_float = img.astype(np.float32)
# c = 255 / np.log(1 + np.max(img_float))
# log_img = np.uint8(c * np.log(1 + img_float))

# gamma = 0.5
# gamma_img = np.uint8(255 * (img_float/255) ** gamma)

# titles = ['Original', 'Negative', 'Log', 'Gamma']
# images = [img, negative, log_img, gamma_img]

# for i in range(4):
#     plt.subplot(2,2,i+1)
#     plt.imshow(images[i], cmap='gray')
#     plt.title(titles[i])
#     plt.axis('off')

# plt.tight_layout()
# plt.show()

# # DESCRIPTION: These transforms modify pixel values to enhance contrast. Negative flips intensities; 
# # Log expands dark pixels; Gamma (Power-Law) corrects brightness non-linearly.
# # INFERENCE: Gamma correction is superior for overall image enhancement as it can adaptively 
# # brighten or darken an image based on the gamma value.

# # ============================================================
# # 🔷 5. FILTERING
# # ============================================================
# import cv2
# import matplotlib.pyplot as plt

# img = cv2.imread(r'D:\path\filter-me.png')

# if img is None:
#     print("Image not found!")
#     exit()

# average = cv2.blur(img, (5,5))
# gaussian = cv2.GaussianBlur(img, (5,5), 0)
# median = cv2.medianBlur(img, 5)
# bilateral = cv2.bilateralFilter(img, 9, 75, 75)

# titles = ['Original', 'Average', 'Gaussian', 'Median', 'Bilateral']
# images = [img, average, gaussian, median, bilateral]

# for i in range(5):
#     plt.subplot(2,3,i+1)
#     plt.imshow(cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB))
#     plt.title(titles[i])
#     plt.axis('off')

# plt.tight_layout()
# plt.show()

# # DESCRIPTION: Filtering techniques are used for smoothing and noise reduction. Linear filters 
# # (Average, Gaussian) blur everything, while Non-linear (Median, Bilateral) are more selective.
# # INFERENCE: Bilateral filtering is the most advanced as it reduces noise while preserving 
# # sharp edges, unlike Gaussian which blurs across edges.

# # ============================================================
# # 🔷 6. FOURIER
# # ============================================================
# import cv2
# import numpy as np
# import matplotlib.pyplot as plt

# def fourier_transform(path, title):
#     img = cv2.imread(path, 0)

#     if img is None:
#         print("Error loading", path)
#         return

#     dft = cv2.dft(np.float32(img), flags=cv2.DFT_COMPLEX_OUTPUT)
#     dft_shift = np.fft.fftshift(dft)

#     magnitude = cv2.magnitude(dft_shift[:,:,0], dft_shift[:,:,1])
#     spectrum = np.log1p(magnitude)

#     plt.figure(figsize=(10,4))

#     plt.subplot(1,2,1)
#     plt.imshow(img, cmap='gray')
#     plt.title(title)
#     plt.axis('off')

#     plt.subplot(1,2,2)
#     plt.imshow(spectrum, cmap='gray')
#     plt.title("Fourier Spectrum")
#     plt.axis('off')

#     plt.tight_layout()
#     plt.show()

# fourier_transform("square.png", "Geometric")
# fourier_transform("landscape.jpg", "Natural")
# fourier_transform("checkerboard.png", "Pattern")

# # DESCRIPTION: The Fourier Transform decomposes an image into its frequency components. 
# # Low frequencies represent smooth areas, and high frequencies represent edges/noise.
# # INFERENCE: This allows for frequency-domain processing, such as applying Low-Pass 
# # filters to blur an image or High-Pass filters to sharpen it.

# # ============================================================
# # 🔷 7. HOG + SVM FULL
# # ============================================================
# import cv2
# import os
# import numpy as np
# from sklearn.svm import LinearSVC
# from sklearn.metrics import classification_report
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler

# def extract_hog(image):
#     image = cv2.resize(image, (64,128))
#     hog = cv2.HOGDescriptor((64,128),(16,16),(8,8),(8,8),9)
#     return hog.compute(image).flatten()

# def load_dataset(path):
#     X, y = [], []
#     for label in os.listdir(path):
#         label_path = os.path.join(path, label)
#         if not os.path.isdir(label_path):
#             continue

#         for file in os.listdir(label_path):
#             img = cv2.imread(os.path.join(label_path,file), 0)
#             if img is None:
#                 continue
#             X.append(extract_hog(img))
#             y.append(label)

#     return np.array(X), np.array(y)

# dataset_path = "dataset"

# if not os.path.exists(dataset_path):
#     print("Dataset not found!")
#     exit()

# X, y = load_dataset(dataset_path)

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# scaler = StandardScaler()
# X_train = scaler.fit_transform(X_train)
# X_test = scaler.transform(X_test)

# clf = LinearSVC(max_iter=10000, dual=False)
# clf.fit(X_train, y_train)

# y_pred = clf.predict(X_test)
# print(classification_report(y_test, y_pred))

# def classify(img_path):
#     img = cv2.imread(img_path, 0)
#     if img is None:
#         return None
#     feat = extract_hog(img)
#     feat = scaler.transform([feat])
#     return clf.predict(feat)[0]

# print("Prediction:", classify("test_image.jpg"))

# DESCRIPTION: Histogram of Oriented Gradients (HOG) extracts structural features, which 
# # are then classified by a Linear Support Vector Machine (SVM).
# # INFERENCE: Excellent for pedestrian detection and simple object recognition where 
# # shape is the primary identifying factor, but lacks the depth of neural networks.

# # ============================================================
# # 🔷 8. GABOR
# # ============================================================
# import cv2
# import numpy as np
# import matplotlib.pyplot as plt

# # Load image
# img = cv2.imread('sample.jpg', cv2.IMREAD_GRAYSCALE)

# if img is None:
#     print("Image not found!")
#     exit()

# # Gabor parameters
# ksize = 31
# sigma = 4.0
# theta = np.pi / 4
# lambd = 10.0
# gamma = 0.5
# psi = 0

# # Kernel
# kernel = cv2.getGaborKernel((ksize, ksize), sigma, theta, lambd, gamma, psi, ktype=cv2.CV_32F)

# # Apply filter
# filtered_img = cv2.filter2D(img, cv2.CV_32F, kernel)
# filtered_img = cv2.normalize(filtered_img, None, 0, 255, cv2.NORM_MINMAX)
# filtered_img = np.uint8(filtered_img)

# # Normalize kernel for display
# kernel_display = cv2.normalize(kernel, None, 0, 255, cv2.NORM_MINMAX)

# # Display
# plt.figure(figsize=(10,5))

# plt.subplot(1,3,1)
# plt.title('Original')
# plt.imshow(img, cmap='gray')
# plt.axis('off')

# plt.subplot(1,3,2)
# plt.title('Gabor Kernel')
# plt.imshow(kernel_display, cmap='gray')
# plt.axis('off')

# plt.subplot(1,3,3)
# plt.title('Filtered')
# plt.imshow(filtered_img, cmap='gray')
# plt.axis('off')

# plt.tight_layout()
# plt.show()
# DESCRIPTION: Gabor filters are linear filters used for texture analysis and edge detection 
# # at specific orientations and scales, mimicking human visual perception.
# # INFERENCE: Gabor filters are highly effective for pattern recognition and distinguishing 
# # between different textures or orientations within a complex scene.

# # ============================================================
# # 🔷 9. CNN (FULL TRAINING)
# # ============================================================
# # ==============================
# # CNN vs HOG Comparison Pipeline
# # ==============================

# import os
# import numpy as np
# import matplotlib.pyplot as plt
# import tensorflow as tf
# from tensorflow.keras import layers, models
# from tensorflow.keras.applications import MobileNetV2
# from tensorflow.keras.preprocessing.image import ImageDataGenerator
# from sklearn.metrics import classification_report

# # ------------------------------
# # 1. DATASET PATH (CHANGE THIS)
# # ------------------------------
# dataset_path = "dataset"  # structure: dataset/train/cats, dataset/train/dogs

# train_dir = os.path.join(dataset_path, "train")
# val_dir = os.path.join(dataset_path, "val")

# IMG_SIZE = (128, 128)
# BATCH_SIZE = 32

# # ------------------------------
# # 2. PREPROCESSING + AUGMENTATION
# # ------------------------------
# train_datagen = ImageDataGenerator(
#     rescale=1./255,
#     rotation_range=20,
#     zoom_range=0.2,
#     horizontal_flip=True
# )

# val_datagen = ImageDataGenerator(rescale=1./255)

# train_data = train_datagen.flow_from_directory(
#     train_dir,
#     target_size=IMG_SIZE,
#     batch_size=BATCH_SIZE,
#     class_mode='binary'
# )

# val_data = val_datagen.flow_from_directory(
#     val_dir,
#     target_size=IMG_SIZE,
#     batch_size=BATCH_SIZE,
#     class_mode='binary',
#     shuffle=False
# )

# # ------------------------------
# # 3. CUSTOM CNN MODEL
# # ------------------------------
# cnn_model = models.Sequential([
#     layers.Conv2D(32, (3,3), activation='relu', input_shape=(128,128,3)),
#     layers.MaxPooling2D(2,2),

#     layers.Conv2D(64, (3,3), activation='relu'),
#     layers.MaxPooling2D(2,2),

#     layers.Conv2D(128, (3,3), activation='relu'),
#     layers.MaxPooling2D(2,2),

#     layers.Flatten(),
#     layers.Dense(128, activation='relu'),
#     layers.Dense(1, activation='sigmoid')
# ])

# cnn_model.compile(
#     optimizer='adam',
#     loss='binary_crossentropy',
#     metrics=['accuracy']
# )

# print("\nTraining Custom CNN...\n")
# cnn_model.fit(train_data, epochs=5, validation_data=val_data)

# # ------------------------------
# # 4. EVALUATE CNN
# # ------------------------------
# y_true = val_data.classes
# y_pred_cnn = (cnn_model.predict(val_data) > 0.5).astype("int32")

# print("\n--- CNN Classification Report ---")
# print(classification_report(y_true, y_pred_cnn))

# # ------------------------------
# # 5. PRETRAINED MODEL (MobileNetV2)
# # ------------------------------
# base_model = MobileNetV2(
#     input_shape=(128,128,3),
#     include_top=False,
#     weights='imagenet'
# )

# base_model.trainable = False  # freeze base

# x = base_model.output
# x = layers.GlobalAveragePooling2D()(x)
# x = layers.Dense(128, activation='relu')(x)
# output = layers.Dense(1, activation='sigmoid')(x)

# transfer_model = models.Model(inputs=base_model.input, outputs=output)

# transfer_model.compile(
#     optimizer='adam',
#     loss='binary_crossentropy',
#     metrics=['accuracy']
# )

# print("\nTraining Transfer Learning Model...\n")
# transfer_model.fit(train_data, epochs=5, validation_data=val_data)

# # ------------------------------
# # 6. EVALUATE TRANSFER MODEL
# # ------------------------------
# y_pred_transfer = (transfer_model.predict(val_data) > 0.5).astype("int32")

# print("\n--- Transfer Learning Classification Report ---")
# print(classification_report(y_true, y_pred_transfer))

# # ------------------------------
# # 7. COMPARISON
# # ------------------------------
# print("\n========== COMPARISON ==========")
# print("Custom CNN vs Transfer Learning (MobileNetV2)")
# print("Check Accuracy, Precision, Recall, F1 above")
# print("Transfer learning usually performs better with less training.")

# # ------------------------------
# # 8. DISCUSSION (PRINTED)
# # ------------------------------
# print("\n========== DISCUSSION ==========")

# print("""
# Handcrafted Features (HOG):
# + Simple and fast
# + Works with small datasets
# - Limited feature representation
# - Cannot capture complex patterns

# CNN (Deep Learning):
# + Automatically learns features
# + High accuracy for complex data
# + Robust to variations
# - Requires large data
# - Computationally expensive

# Conclusion:
# CNNs outperform HOG in most real-world tasks, especially image classification problems like cats vs dogs.
# """)
# DESCRIPTION: A Convolutional Neural Network (CNN) learns spatial hierarchies of features 
# # automatically. Transfer learning leverages pre-trained models (MobileNetV2) for higher accuracy.
# # INFERENCE: CNNs significantly outperform manual feature extraction (HOG) by automatically 
# # learning complex patterns, though they require more data and compute.

# # ============================================================
# # 🔷 10. RCNN FULL
# # ============================================================
# # ============================================
# # Blood Cell Detection using Faster R-CNN (BCCD)
# # ============================================

# import torch
# import torchvision
# from torchvision.models.detection import fasterrcnn_resnet50_fpn
# from torchvision.transforms import functional as F
# from torch.utils.data import Dataset, DataLoader
# import cv2
# import os
# import numpy as np
# import xml.etree.ElementTree as ET
# import matplotlib.pyplot as plt

# # ------------------------------
# # 1. DATASET CLASS (REAL XML PARSING)
# # ------------------------------
# class BCCDDataset(Dataset):
#     def __init__(self, img_dir, ann_dir):
#         self.img_dir = img_dir
#         self.ann_dir = ann_dir
#         self.images = [f for f in os.listdir(img_dir) if f.endswith(".jpg")]

#         # Label mapping
#         self.label_map = {
#             "RBC": 1,
#             "WBC": 2,
#             "Platelets": 3
#         }

#     def __len__(self):
#         return len(self.images)

#     def __getitem__(self, idx):
#         img_name = self.images[idx]
#         img_path = os.path.join(self.img_dir, img_name)
#         ann_path = os.path.join(self.ann_dir, img_name.replace(".jpg", ".xml"))

#         # Load image
#         img = cv2.imread(img_path)
#         img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

#         # Parse XML
#         tree = ET.parse(ann_path)
#         root = tree.getroot()

#         boxes = []
#         labels = []

#         for obj in root.findall("object"):
#             label = obj.find("name").text
#             bbox = obj.find("bndbox")

#             xmin = int(bbox.find("xmin").text)
#             ymin = int(bbox.find("ymin").text)
#             xmax = int(bbox.find("xmax").text)
#             ymax = int(bbox.find("ymax").text)

#             boxes.append([xmin, ymin, xmax, ymax])
#             labels.append(self.label_map[label])

#         boxes = torch.as_tensor(boxes, dtype=torch.float32)
#         labels = torch.as_tensor(labels, dtype=torch.int64)

#         target = {
#             "boxes": boxes,
#             "labels": labels
#         }

#         img = F.to_tensor(img)

#         return img, target

# # ------------------------------
# # 2. LOAD DATASET
# # ------------------------------
# dataset = BCCDDataset("images/", "annotations/")
# data_loader = DataLoader(dataset, batch_size=2, shuffle=True,
#                          collate_fn=lambda x: tuple(zip(*x)))

# # ------------------------------
# # 3. LOAD MODEL (PRETRAINED)
# # ------------------------------
# model = fasterrcnn_resnet50_fpn(pretrained=True)

# # Modify classifier for 4 classes (background + 3 cell types)
# num_classes = 4
# in_features = model.roi_heads.box_predictor.cls_score.in_features

# model.roi_heads.box_predictor = torchvision.models.detection.faster_rcnn.FastRCNNPredictor(
#     in_features, num_classes
# )

# device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# model.to(device)

# # ------------------------------
# # 4. TRAINING
# # ------------------------------
# optimizer = torch.optim.Adam(model.parameters(), lr=0.0001)

# model.train()
# for epoch in range(5):
#     total_loss = 0

#     for images, targets in data_loader:
#         images = [img.to(device) for img in images]
#         targets = [{k: v.to(device) for k, v in t.items()} for t in targets]

#         loss_dict = model(images, targets)
#         loss = sum(loss for loss in loss_dict.values())

#         optimizer.zero_grad()
#         loss.backward()
#         optimizer.step()

#         total_loss += loss.item()

#     print(f"Epoch {epoch+1}, Loss: {total_loss:.4f}")

# # ------------------------------
# # 5. INFERENCE
# # ------------------------------
# model.eval()

# test_img = cv2.imread("test.jpg")
# test_img_rgb = cv2.cvtColor(test_img, cv2.COLOR_BGR2RGB)

# img_tensor = F.to_tensor(test_img_rgb).to(device)

# with torch.no_grad():
#     prediction = model([img_tensor])

# boxes = prediction[0]['boxes'].cpu().numpy()
# labels = prediction[0]['labels'].cpu().numpy()
# scores = prediction[0]['scores'].cpu().numpy()

# # Label reverse map
# label_map_rev = {
#     1: "RBC",
#     2: "WBC",
#     3: "Platelets"
# }

# # ------------------------------
# # 6. VISUALIZATION
# # ------------------------------
# for i, box in enumerate(boxes):
#     if scores[i] > 0.5:
#         x1, y1, x2, y2 = map(int, box)
#         label = label_map_rev.get(labels[i], "Unknown")

#         cv2.rectangle(test_img_rgb, (x1,y1), (x2,y2), (0,255,0), 2)
#         cv2.putText(test_img_rgb, label, (x1, y1-5),
#                     cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,0,0), 1)

# plt.figure(figsize=(8,6))
# plt.imshow(test_img_rgb)
# plt.title("Blood Cell Detection (R-CNN)")
# plt.axis('off')
# plt.show()

# # ------------------------------
# # 7. DISCUSSION
# # ------------------------------
# print("\n========== DISCUSSION ==========")
# print("""
# Faster R-CNN:
# + Detects multiple cells with bounding boxes
# + Classifies RBC, WBC, Platelets
# + High accuracy for medical images

# Limitations:
# - Requires labeled bounding boxes (XML)
# - Computationally expensive
# - Slower than YOLO

# Conclusion:
# R-CNN is suitable for precise medical detection tasks.
# """)
# DESCRIPTION: Faster R-CNN uses a Region Proposal Network (RPN) to identify object locations 
# # and a classifier to label them.
# # INFERENCE: It is a "Two-Stage" detector, offering very high precision for complex tasks 
# # like medical image analysis, though it is slower than real-time models.

# # ============================================================
# # 🔷 11. YOLO FULL
# # ============================================================
# # ============================================
# # Autonomous Robot Object Detection using YOLO
# # ============================================

# # ============================================================
# # 🔷 11. MODERN YOLOv8 (Auto-Download & Jupyter Ready)
# # ============================================================
# # !pip install ultralytics  # Run this in a cell if not installed

# import cv2
# from ultralytics import YOLO
# import matplotlib.pyplot as plt
# import os

# # 1. LOAD MODEL (Automatically downloads 'yolov8n.pt' if not present)
# # 'n' stands for 'nano'—the fastest version for quick testing
# model = YOLO('yolov8n.pt') 

# # 2. PATH SETUP
# # Use a sample image path or a URL (YOLOv8 can fetch from web too!)
# image_path = "sample_image.jpg" 

# # Create a dummy image if one doesn't exist for the demo
# if not os.path.exists(image_path):
#     import numpy as np
#     dummy_img = np.zeros((400, 600, 3), dtype=np.uint8)
#     cv2.putText(dummy_img, "Add a real image to test!", (50, 200), 
#                 cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
#     cv2.imwrite(image_path, dummy_img)

# # 3. RUN INFERENCE
# # YOLOv8 handles preprocessing (resize, normalize) automatically
# results = model(image_path)

# # 4. VISUALIZE IN JUPYTER
# # We use Matplotlib because cv2.imshow() can crash Jupyter kernels
# for r in results:
#     im_array = r.plot()  # Plot the predictions on the image
#     plt.figure(figsize=(10, 6))
#     plt.imshow(cv2.cvtColor(im_array, cv2.COLOR_BGR2RGB))
#     plt.axis('off')
#     plt.title("YOLOv8 Detection Result")
#     plt.show()

# # 5. ACCESSING DATA (Optional: for your reports/metrics)
# for r in results:
#     print(f"Detected {len(r.boxes)} objects.")
#     for box in r.boxes:
#         print(f"Class: {model.names[int(box.cls)]}, Confidence: {box.conf.item():.2f}")

# from sklearn.metrics import precision_score, recall_score, f1_score

# # Example (replace with real labels if available)
# y_true = ["person", "car"]
# y_pred = [model.names[int(box.cls)] for box in r.boxes]

# precision = precision_score(y_true, y_pred, average='micro', zero_division=0)
# recall = recall_score(y_true, y_pred, average='micro', zero_division=0)
# f1 = f1_score(y_true, y_pred, average='micro', zero_division=0)

# print("\nMetrics:")
# print("Precision:", precision)
# print("Recall:", recall)
# print("F1 Score:", f1)

# # ... (Previous code remains the same until Step 5)

# # 5. ACCESSING DATA & MOCK EVALUATION
# for r in results:
#     detections = [model.names[int(box.cls)] for box in r.boxes]
#     print(f"Detected {len(detections)} objects: {detections}")

#     # To make metrics work for a demo, we ensure lengths match
#     # Real-world tip: Use model.val() for actual mAP/Precision/Recall
#     y_true = ["person", "car"] 
    
#     # Simple fix to prevent crash: truncate or pad y_pred to match y_true length
#     # NOTE: This is just for code execution, not real scientific accuracy!
#     y_pred = detections[:len(y_true)] + ["none"] * max(0, len(y_true) - len(detections))
#     y_pred = y_pred[:len(y_true)] 

#     precision = precision_score(y_true, y_pred, average='micro', zero_division=0)
#     print(f"Demo Precision: {precision:.2f}")

# # This evaluates the model on the COCO128 dataset (small & fast)
# metrics = model.val(data='coco128.yaml') 
# print(f"Mean Average Precision (mAP50): {metrics.box.map50}")
# # ------------------------------
# # 8. DISCUSSION
# # ------------------------------
# print("\n========== CRITICAL ANALYSIS ==========")
# print("""
# YOLO Strengths:
# + Real-time detection (very fast)
# + Detects multiple objects in one pass
# + Suitable for robotics navigation

# Limitations:
# - Lower accuracy than R-CNN in complex scenes
# - Struggles with small objects
# - Requires GPU for best performance

# Improvements:
# - Use YOLOv8 or YOLOv5 (better accuracy)
# - Apply tracking (DeepSORT)
# - Optimize for edge devices (TensorRT)

# Conclusion:
# YOLO is best suited for autonomous robots due to its speed and efficiency.
# """)

# DESCRIPTION: "You Only Look Once" (YOLO) is a "One-Stage" detector that predicts bounding 
# # boxes and class probabilities directly from full images in one pass.
# # INFERENCE: YOLO is the industry standard for real-time applications (robotics, video) 
# # because of its incredible speed-to-accuracy ratio compared to R-CNN.