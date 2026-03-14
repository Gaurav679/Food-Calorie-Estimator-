from dotenv import load_dotenv
load_dotenv()
from PIL import Image
import  streamlit as st
import os 
from google import genai
import google.generativeai as genai 

genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))

def get_gemini_response(input_prompt, image):
    model = genai.GenerativeModel('gemini-2.0-flash')
    response = model.generate_content([input_prompt, image[0]])
    return response.text


def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()

        image_parts = [
            {
                "mime_type": uploaded_file.type,
                "data": bytes_data
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("No file uploaded")

st.set_page_config(page_title="Calories Advisor APP")

st.header("Calories Advisor APP")
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
image=""
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.", use_column_width=True)

submit = st.button("Tell me about the total calories")

input_prompt = """
You are a certified nutrition expert. Analyze the food items shown in the image and perform the following tasks:

1. Identify each food item clearly.
2. Estimate the calories for each item.
3. Present the result in this format:

   1. <Food Item 1> – <Calories>
   2. <Food Item 2> – <Calories>
   ---
   Provide totals and summaries after listing.

4. Calculate the total calorie intake of the entire meal.

5. Evaluate whether the overall meal is healthy or not. Provide a brief explanation.

6. Provide an estimated percentage breakdown of:
   - Carbohydrates
   - Proteins
   - Fats
   - Fiber
   - Sugars

7. Offer short diet or health recommendations based on the meal.

Be accurate, structured, and concise.
"""
if submit:
    image_data = input_image_setup(uploaded_file)
    response = get_gemini_response(input_prompt, image_data)
    st.header("The Response is")
    st.write(response)
