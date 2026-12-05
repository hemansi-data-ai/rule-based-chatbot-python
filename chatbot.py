import re

responses = {
     # Topic 1: Greetings
    r"\b(hi|hello|hey|good morning|good evening)\b":
        "Hello! Nice to meet you.",

    # Topic 2: Personal Introduction
    r"\b(what is your name|your name|who are you)\b":
        "I am a Python rule-based chatbot.",

    r"\bhow are you\b":
        "I am doing great! Thank you for asking.",

    # Topic 3: Education and Career
    r"\bwhat is python\b":
        "Python is a popular programming language.",

    r"\bwhat is machine learning\b":
        "Machine Learning is a branch of AI that enables computers to learn from data.",

    r"\bwhat is artificial intelligence\b":
        "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",

    r"\bwhat is your career goal\b":
        "My goal is to help users by answering their questions.",
        
    # Topic 4: General Knowledge

    r"\bwhat is the capital of india\b":
        "New Delhi is the capital of India.",

    r"\bhow many days in a week\b":
        "There are 7 days in a week.",

    r"\bwhat is the largest planet\b":
        "Jupiter is the largest planet in our solar system.",

    r"\bwho developed python\b":
        "Python was created by Guido van Rossum.",
     
    # Exit
    r"\b(bye|goodbye|exit|quit)\b":
       "Goodbye! Have a nice day."}


def preprocess_msg(msg):
  msg = msg.lower()
  msg = msg.strip()
  msg = msg.replace("?", "")
  msg = msg.replace("!", "")
  msg = msg.replace(".", "")
  return msg


def chatbot_response(user_message):

  msg = preprocess_msg(user_message)
  
  for pattern, response in responses.items():
  
    if re.search(pattern, msg, re.IGNORECASE):
      return response
  
  return "Sorry, I don't understand. Could you ask something else?"


def is_ext_msg(user_message):

  if re.fullmatch(r"\b(bye|goodbye|exit|quit)\b", user_message, re.IGNORECASE):
    return True
  return False

