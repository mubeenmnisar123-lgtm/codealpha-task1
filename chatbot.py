import time
def get_greeting():
    current_hour = time.localtime().tm_hour
    if current_hour < 12:
        return "Good morning!"
    elif current_hour < 18:
        return "Good afternoon!"
    else:
        return "Good evening!"

# 2. Main Chatbot Program
print("====================")
print(get_greeting() + " Welcome to the AI Chatbot!")
print("=======================")
print("Type 'help' to see instructions.")
print("Type 'exit' to close the chat.")
print("=====================\n")
last_topic = "Nothing yet"
while True:
    # Get text from the user
    user_text = input("You: ").strip().lower()
    # Check 1: Exit condition
    if user_text == "exit" or user_text == "quit":
        print("Chatbot: Goodbye! Have a great day.")
        break     
    # Check 2: Skip if the user typed nothing
    if user_text == "":
        continue
    if "hello" in user_text or "hi" in user_text:
        reply = "Hello! How can I help you today?"
        last_topic = "Greetings"  
    elif "help" in user_text:
        reply ="I can answer questions about 'bus pass' bookings or show you what we talked about last."  
    elif "bus" in user_text or "pass" in user_text or "ticket" in user_text:
        reply = "You can book a bus pass online. We use QR codes to verify your ticket."
        last_topic = "Bus pass booking"
    elif "last" in user_text or "history" in user_text:
        reply = "The last thing we talked about was: " + last_topic 
    elif "thank you" in user_text or "thanks" in user_text:
        reply = "You are welcome!"  
    else:
        reply = "I am sorry, I do not understand that. Please try typing 'help'."

    print("Chatbot: " + reply + "\n")
