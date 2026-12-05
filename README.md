# Smart Diabetes Risk Assistant

A Streamlit web adaptation of the original Tkinter educational diabetes-risk project.

## What it does
- Collects age, height, weight, glucose, fasting status, family history, activity, and eating-habit inputs.
- Calculates BMI.
- Applies a transparent rule-based point system.
- Shows LOW / MODERATE / HIGH educational indicators, contributing factors, and suggested next steps.
- Allows downloading a plain-text report.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Open https://share.streamlit.io and sign in with GitHub.
2. Choose **Create app**.
3. Select this repository, branch `main`, and main file path `app.py`.
4. Deploy.

## Important limitation
This project is a rule-based educational demonstration, not a Machine Learning model, validated clinical risk calculator, or medical diagnosis. Its point score is not a probability of developing diabetes. It cannot replace laboratory testing or professional medical advice.
