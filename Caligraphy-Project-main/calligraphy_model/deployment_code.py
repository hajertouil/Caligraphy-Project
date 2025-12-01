
# ============================================================
# CODE POUR DÉPLOIEMENT - CLASSIFICATION CALLIGRAPHIE
# ============================================================

import tensorflow as tf
import numpy as np
import cv2
import albumentations as A
import json

# Configuration
MODEL_PATH = "calligraphy_classifier.keras"
MAPPING_PATH = "style_mapping.json"
IMG_SIZE = 512

# Charger modèle et mapping
model = tf.keras.models.load_model(MODEL_PATH)
with open(MAPPING_PATH, 'r') as f:
    style_mapping = json.load(f)

# Fonction CLAHE
def preprocess_clahe(image):
    lab = cv2.cvtColor(image, cv2.COLOR_RGB2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    l = clahe.apply(l)
    enhanced = cv2.merge([l, a, b])
    return cv2.cvtColor(enhanced, cv2.COLOR_LAB2RGB)

# FONCTION PRINCIPALE
def predict_calligraphy_style(image_path_or_array):
    """
    Prédire le style de calligraphie

    Args:
        image_path_or_array: Chemin image ou array numpy

    Returns:
        str: Style prédit (ex: 'diwani')
    """
    # Charger image
    if isinstance(image_path_or_array, str):
        img = cv2.imread(image_path_or_array)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    else:
        img = image_path_or_array

    # Prétraiter
    img = preprocess_clahe(img)

    transform = A.Compose([
        A.LongestMaxSize(IMG_SIZE),
        A.PadIfNeeded(IMG_SIZE, IMG_SIZE, border_mode=cv2.BORDER_CONSTANT, fill=255),
        A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])

    img_processed = transform(image=img)['image']
    img_batch = np.expand_dims(img_processed, axis=0)

    # Prédire
    predictions = model.predict(img_batch, verbose=0)[0]
    predicted_idx = str(np.argmax(predictions))
    predicted_style = style_mapping[predicted_idx]

    return predicted_style

# EXEMPLE D'UTILISATION
if __name__ == "__main__":
    # Test
    style = predict_calligraphy_style("image.jpg")
    print(f"Style détecté: {style}")

    # Pour LLM prompt
    prompt = f"Analyse cette calligraphie de style {style}. Explique ses caractéristiques..."
