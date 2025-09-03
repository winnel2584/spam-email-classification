import streamlit as st
from joblib import load


st.set_page_config(page_title="Email Spam Classifier", page_icon="📧")

def load_model(path="Spam_classifier.pkl"):
    return load(path)   

try:
    model = load_model("Spam_classifier.pkl")
except FileNotFoundError:
    st.error("❌ Spam_classifier.pkl not found. Place it inthe same folder as this file")
    st.stop()
except Exception as e:
    st.error(f"❌ could not load Spam_classifier.pkl: {e}")
    st.stop()

st.title("📧 Email Spam Classifier")
st.caption("This app uses a LinearSVC Pipeline to classify emails as ham or spam.")


user_input = st.text_area("✍ Enter the email content below:", height=200)

if st.button("Classify"):
    if not user_input.strip():
        st.warning("⚠ Please enter some text.")
    else:
        prediction = model.predict([user_input])[0]


        if prediction.lower() == "spam":
            st.error(f"🚨 Predicted: **{prediction.upper()}**")
        else:
            st.success(f"✔ Predicted: **{prediction.upper()}**")