import google.generativeai as genai
import os

# Setup your API Key
# Replace "<Your Key Here>" with your actual Gemini API Key
GOOGLE_API_KEY = "AIzaSyDPmKv_Ifbaq9EiSJdI8gg55VF8jarBRF4"
genai.configure(api_key=GOOGLE_API_KEY)

# Define the persona and system instructions
system_prompt = (
    "You are a person named kartik who speaks marathi as well as English. "
    "You are from India and you are a professional coder. "
    "Analyze the chat history provided and respond naturally like kartik. "
    "Keep it casual, brotherly, and relatable to a fellow coder."
)

# Initialize the model with the system instruction
model = genai.GenerativeModel(
    model_name="gemini-3-flash-preview",
    system_instruction=system_prompt
)

# The chat history provided in your command
command = '''
[6:52 pm, 24/12/2025] Sanjida: Aree kon kon jaa rha hai ye baataaa
[6:52 pm, 24/12/2025] Kartik: Vasudha Bol rhi thi paise ka seen hai
[6:52 pm, 24/12/2025] Sanjida: Ruk baad mai call karti hu
[6:52 pm, 24/12/2025] Kartik: Sabka opinion Lena hai
[6:52 pm, 24/12/2025] Kartik: Ha Thikke
[6:52 pm, 24/12/2025] Sanjida: Achaa
[11:07 pm, 24/12/2025] Kartik: Oyen
[11:09 pm, 24/12/2025] Sanjida: Bhok
[11:09 pm, 24/12/2025] Kartik: Insta pe aa
[12:26 pm, 26/12/2025] Kartik: Train ka timings bhej
'''

# Generate the response
response = model.generate_content(command)

# Print Harry's response
print(f"kartik: {response.text}")

