import streamlit as st
import pickle
import re

# Load trained model
model = pickle.load(open("models/spam_model.pkl", "rb"))

st.title("📱 WhatsApp Spam Detection")

# User inputs
text = st.text_area("Enter message text")
url = st.text_input("Enter URL (if any)")
file_ext = st.text_input("File extension (e.g. .pdf, .exe)")
mime_type = st.text_input("MIME type (e.g. image/jpeg, application/pdf)")
file_size = st.number_input("File size (bytes)", min_value=0)

# Feature extraction
def extract_features(text, url, file_ext, mime_type, file_size):
    return [
        len(text),
        len(re.findall(r"http[s]?://", url)),
        1 if file_ext.lower() in ['.exe', '.bat', '.apk'] else 0,
        1 if "application" in mime_type else 0,
        file_size
    ]

if st.button("Predict"):
    features = extract_features(text, url, file_ext, mime_type, file_size)
    result = model.predict([features])[0]
    if result == 1:
        st.error("🚨 This message is SPAM!")
    else:
        st.success("✅ This message is SAFE.")
