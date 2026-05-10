# Oil Detection Streamlit App

A Streamlit web application for detecting oil in images using a pre-trained EfficientNet V2 model.

## Features
- Upload images (PNG, JPG, JPEG)
- Real-time prediction using a trained deep learning model
- Confidence scores for predictions

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd <repo-directory>
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Model

The model is loaded from:
`C:\Users\Admin\Downloads\ai_project\models\best_model.pth`

## Deployment

To deploy to the internet:
1. Push this repository to GitHub
2. Use Streamlit Cloud or another hosting service

For Streamlit Cloud:
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Deploy from your repository
