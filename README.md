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

Run the Streamlit app locally:
```bash
streamlit run app.py/app_temp.py
```

The app will open in your browser at `http://localhost:8501`

## Docker image

Build the Docker image from the repository root:
```bash
docker build -t oil-detection-app .
```

Run the container:
```bash
docker run --rm -p 8501:8501 oil-detection-app
```

Then open `http://localhost:8501` in your browser.

## Model

The model is loaded from the repository `models/best_model.pth` file.

## Deployment

To deploy to the internet:
1. Push this repository to GitHub
2. Use Streamlit Cloud or another hosting service

For Streamlit Cloud:
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Deploy from your repository
