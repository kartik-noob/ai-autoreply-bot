import time
import pyautogui
import pyperclip
import google.generativeai as genai

# --- CONFIGURATION ---
# Note: Use an environment variable or change this key if it's leaked.
GOOGLE_API_KEY = "AIzaSyDPmKv_Ifbaq9EiSJdI8gg55VF8jarBRF4" 
genai.configure(api_key=GOOGLE_API_KEY)

# Coordinates (IMPORTANT: These must be where your WhatsApp window is)
CHAT_INPUT_POS = (1239, 1046) 
SELECT_START_POS = (711, 195)
SELECT_END_POS = (1838, 929)
RESET_CLICK_POS = (1239, 1047)

SYSTEM_PROMPT = (
    "You are Kartik, Speak Marathi and English naturally. "
    "Respond like a gentleman. Keep it short. "
    "Just give the message, do not add 'Kartik:' or any prefixes."
)

def get_chat_history():
    """Clicks and drags to copy text from WhatsApp."""
    # Click input to focus
    pyautogui.click(CHAT_INPUT_POS)
    time.sleep(0.5)

    # Drag to select
    pyautogui.moveTo(SELECT_START_POS)
    pyautogui.dragTo(SELECT_END_POS, duration=1.2, button='left')

    # Copy to clipboard
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5) 
    
    # Deselect
    pyautogui.click(RESET_CLICK_POS)
    
    return pyperclip.paste()

def generate_response(history):
    """Sends history to Gemini 3 Flash and gets the reply."""
    model = genai.GenerativeModel(
        model_name="gemini-3-flash-preview", 
        system_instruction=SYSTEM_PROMPT
    )
    response = model.generate_content(history)
    return response.text.strip()

def send_reply_to_whatsapp(reply_text):
    """This moves the text from the code into WhatsApp."""
    # 1. Copy the AI's reply to your clipboard
    pyperclip.copy(reply_text)
    
    # 2. Click the WhatsApp input box to make sure the cursor is blinking there
    pyautogui.click(CHAT_INPUT_POS)
    time.sleep(0.5)
    
    # 3. Paste the text using Ctrl+V
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.5)
    
    # 4. Press Enter to send it!
    pyautogui.press('enter')

def main():
    print("🚀 Kartik AI is starting...")
    
    # Step 1: Get the chat text
    chat_history = get_chat_history()
    
    if not chat_history.strip():
        print("❌ No chat history found on screen.")
        return

    # Step 2: Get AI reply
    print("🤖 AI is thinking...")
    ai_text = generate_response(chat_history)
    
    # Step 3: Send it to WhatsApp (Not just printing it!)
    send_reply_to_whatsapp(ai_text)

    print(f"✅ Successfully sent: {ai_text}")

if __name__ == "__main__":
    main()