import streamlit as st
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
from pathlib import Path

# Load the model
@st.cache_resource
def load_model():
    repo_root = Path(__file__).resolve().parent.parent
    model_path = repo_root / "models" / "best_model.pth"
    num_classes = 1  # Based on the notebook
    model = models.efficientnet_v2_s(weights="DEFAULT")
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, num_classes)
    model.load_state_dict(torch.load(model_path, map_location=torch.device('cpu')))
    model.eval()
    return model

model = load_model()

# Define transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

st.title("Oil Detection App")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Preprocess
    img_tensor = transform(image).unsqueeze(0)

    # Predict
    with torch.no_grad():
        output = model(img_tensor)
        prob = torch.sigmoid(output).item()
        pred_class = 1 if prob > 0.5 else 0

    # Display result
    if pred_class == 0:
        st.write(f"Prediction: Not Oil (Confidence: {1-prob:.2f})")
    else:
        st.write(f"Prediction: Oil (Confidence: {prob:.2f})")