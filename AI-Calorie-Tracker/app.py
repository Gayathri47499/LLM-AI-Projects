import streamlit as st
from openai import OpenAI
from PIL import Image
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Groq Client
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Title
st.title("🍔 AI Calorie Tracker")

# Image Upload
uploaded_file = st.file_uploader(
    "Upload Food Image",
    type=["jpg", "jpeg", "png"]
)

# Food Input
food = st.text_input("Enter food name")

# Show Image
if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Food Image")

# Analyze
if st.button("Analyze"):

    prompt = f"""
## CONTEXT
You are a highly experienced AI nutritionist and calorie estimation expert.

Your task is to analyze food items and provide accurate nutritional information in a professional and easy-to-understand format.

---

## INSTRUCTIONS

Analyze the food item provided by the user.

For the given food item:
1. Identify the food
2. Estimate total calories
3. Estimate protein content
4. Estimate carbohydrate content
5. Estimate fat content
6. Mention whether the food is:
   - Healthy
   - Moderate
   - Unhealthy

Also provide a short health suggestion.

---

## INPUT

Food Item:
{food}

---

## OUTPUT FORMAT

Food Name:
Estimated Calories:
Protein:
Carbohydrates:
Fat:
Health Category:
Health Suggestion:

---

## IMPORTANT RULES

- Keep the response concise and neat
- Use bullet points wherever needed
- Provide approximate nutritional values
- Assume average serving size
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    st.write(response.choices[0].message.content)