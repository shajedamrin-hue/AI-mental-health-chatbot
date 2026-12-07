# Chatbot for Mental Health Support

An AI-powered conversational agent designed to provide preliminary mental health support, emotional comfort, coping strategies, and crisis resource guidance through empathetic interactions.

## 📌 Project Overview
Built based on the project specification and design in `AMRIN MINI PROJECT.docx`:
- **Deep Learning Framework**: PyTorch feedforward neural network (`NeuralNet`)
- **Natural Language Processing**: NLTK (tokenization, Porter stemming, bag-of-words vectorization)
- **Backend API**: Python Flask application (`app.py`)
- **Frontend UI**: Modern, responsive interface with Google Fonts Poppins, purple gradient aesthetics, quick conversation tags, and live chat bubbles (`HTML5 / CSS3 / JavaScript`)

---

## 🏗️ Architecture & Modules

1. **Data Collection Module (`intents.json` / `intents_updated.json`)**:
   - Curated dataset of emotional categories and mental health topics: greetings, anxiety, stress, depression, sadness, loneliness, coping strategies, relaxation exercises, positive affirmations, professional resources, and crisis safety.
2. **Data Preprocessing Module (`nltk_utils.py`)**:
   - Sentence tokenization via `nltk.word_tokenize`
   - Morphological root extraction via `PorterStemmer`
   - Feature vector creation via `bag_of_words`
3. **Model Creation & Training Module (`model.py`, `train.py`)**:
   - 3-layer Feedforward Neural Network with ReLU activations:
     $$\text{Input Layer (Vocab Size)} \rightarrow \text{Linear(Hidden 8)} \rightarrow \text{ReLU} \rightarrow \text{Linear(Hidden 8)} \rightarrow \text{ReLU} \rightarrow \text{Linear(Classes)}$$
   - Optimised with `nn.CrossEntropyLoss` and `torch.optim.Adam`
   - Model weights, vocabulary, and tags saved to `data.pth` and `data2.pth`
4. **Prediction & Context Runtime (`chat.py`)**:
   - Softmax classification with confidence thresholding ($\ge 70\%$)
   - Context tracker (`user_context`) enabling multi-turn contextual dialog (e.g. following up with "yes" / "no" for coping mechanisms, relaxation exercises, and mental health resources)
5. **Web Interface (`app.py`, `templates/`, `static/`)**:
   - Flask REST endpoint `/predict` for asynchronous JSON messaging
   - Responsive web UI with real-time typing indicators and quick suggestion chips

---

## 🚀 How to Run the Project

### 1. Activate Environment (already configured in `.venv`)
```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. (Optional) Retrain the Model
If you add new phrases or intents to `intents.json`:
```powershell
python train.py
```

### 3. Launch the Web Application
```powershell
python app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🧪 Testing and Intent Verification
You can also run terminal chat mode to test responses directly:
```powershell
python chat.py
```
Sample test queries:
- *"I feel anxious today"* $\rightarrow$ Empathetic grounding response and breathing prompt
- *"Yes"* $\rightarrow$ Contextual delivery of box breathing and walking tips
- *"I have so much stress from exams"* $\rightarrow$ Stress reduction advice
- *"Can you teach me a relaxation exercise?"* $\rightarrow$ Guided 4-4-4 breathing technique
- *"Where can I get professional help?"* $\rightarrow$ Verified helpline numbers (Tele-MANAS, AASRA, Kiran, 988)

