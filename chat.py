import os
import random
import json
import torch

from model import NeuralNet
from nltk_utils import bag_of_words, tokenize

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# Load intents file
intents_file = 'intents.json'
if not os.path.exists(intents_file) and os.path.exists('intents_updated.json'):
    intents_file = 'intents_updated.json'

with open(intents_file, 'r', encoding='utf-8') as json_data:
    intents = json.load(json_data)

# Load trained model file
FILE = "data.pth"
if not os.path.exists(FILE) and os.path.exists("data2.pth"):
    FILE = "data2.pth"

data = torch.load(FILE, map_location=device)

input_size = data["input_size"]
hidden_size = data["hidden_size"]
output_size = data["output_size"]
all_words = data['all_words']
tags = data['tags']
model_state = data["model_state"]

model = NeuralNet(input_size, hidden_size, output_size).to(device)
model.load_state_dict(model_state)
model.eval()

bot_name = "Star"

# Context tracker
user_context = {
    "last_intent": None
}


def get_response(msg):
    clean_msg = msg.strip().lower()

    # Handle yes/no contextually
    if clean_msg in ["yes", "sure", "yeah", "okay", "yep", "please"]:
        last = user_context.get("last_intent")
        if last == "coping_strategies" or last in ["anxiety", "stress"]:
            return "Great! You can try journaling, box breathing exercises (4 seconds in, hold 4, exhale 4), talking to a trusted friend, or going for a short walk in nature."
        elif last == "resources" or last == "depression":
            return "Here are some helpful resources: 24/7 Helplines like Tele-MANAS (14416) or AASRA (+91 9820466726), local mental health clinics, and licensed therapists via online counseling."
        elif last == "relaxation":
            return "Let's try a relaxation technique: breathe in slowly through your nose for 4 seconds, hold for 4, then exhale gently through your mouth. How does that feel?"
        else:
            return "I'm glad you're open to exploring this. Tell me a bit more about what you'd like support with today."

    if clean_msg in ["no", "not now", "maybe later", "nope", "nah"]:
        return "No problem at all. Take your time, and remember I'm right here whenever you're ready to talk."

    # Preprocessing
    sentence = tokenize(msg)
    X = bag_of_words(sentence, all_words)
    X = X.reshape(1, X.shape[0])
    X = torch.from_numpy(X).to(device)

    # Prediction
    output = model(X)
    _, predicted = torch.max(output, dim=1)
    tag = tags[predicted.item()]

    probs = torch.softmax(output, dim=1)
    prob = probs[0][predicted.item()]

    if prob.item() > 0.70:
        for intent in intents['intents']:
            if tag == intent["tag"]:
                user_context["last_intent"] = tag
                return random.choice(intent['responses'])

    return "I do not understand... Could you please tell me more or rephrase how you're feeling? I am here to support you."
if __name__ == "__main__":
    print(f"Let's chat! (type 'quit' to exit)")
    while True:
        sentence = input("You: ")
        if sentence.strip().lower() == "quit":
            break
        resp = get_response(sentence)
        print(f"{bot_name}: {resp}")
