# ---------------------------------------------------------------
# Import all required libraries
# ---------------------------------------------------------------

import streamlit as st            # For building the web app UI
import numpy as np                # For numerical operations
import tensorflow as tf           # For deep learning model handling
from tensorflow.keras.datasets import imdb     # IMDB dataset from Keras  #type: ignore
from tensorflow.keras.preprocessing import sequence  # For padding sequences   #type: ignore
from tensorflow.keras.models import load_model        # To load saved model    #type: ignore

# ---------------------------------------------------------------
# Load IMDB word index
# ---------------------------------------------------------------

# word_index: dictionary mapping each word to a unique integer index
# Example: {'the': 1, 'and': 2, 'movie': 20, ...}
word_index = imdb.get_word_index()

# reversed_word_index: reverse mapping (integer → word)
# Example: {1: 'the', 2: 'and', 20: 'movie', ...}
# This is useful to decode encoded reviews back into human-readable text
reversed_word_index = {value: key for key, value in word_index.items()}


# ---------------------------------------------------------------
# Load the pre-trained RNN model
# ---------------------------------------------------------------

# Load the model that you trained earlier and saved as "simple_rn_imdb.h5"
# The model predicts whether a review is Positive or Negative
model = load_model("simple_rn_imdb.h5")


# ---------------------------------------------------------------
# Function 1: Decode an encoded review (numbers → words)
# ---------------------------------------------------------------

def decode_review(encoded_review):
    """
    Converts a list of integers (encoded review) back into words.
    Each integer corresponds to a word index in the IMDB dataset.
    The first 3 indices (0,1,2) are reserved for:
      0 → padding, 1 → start token, 2 → unknown words
    So we subtract 3 from each number to get the correct word index.
    """
    # Get the word for each index; if not found, use '?'
    return " ".join([reversed_word_index.get(i - 3, "?") for i in encoded_review])


# ---------------------------------------------------------------
# Function 2: Preprocess user input text
# ---------------------------------------------------------------

def preprocess_text(text):
    """
    Converts raw user text (a movie review) into a format
    that the RNN model can understand.

    Steps:
    1. Lowercase the text and split into words.
    2. Convert each word into its corresponding integer index.
       - word_index.get(word, 2): gets the index of the word if it exists,
         otherwise returns 2 (which means "unknown word").
       - We add +3 because Keras reserves 0,1,2 for padding/start/unknown.
    3. Pad or truncate the review to a fixed length (500 words).
       - This ensures all inputs to the model have the same shape.
    """
    words = text.lower().split()                                # Step 1
    encoded_review = [word_index.get(word, 2) + 3 for word in words]  # Step 2
    padded_review = sequence.pad_sequences([encoded_review], maxlen=500)  # Step 3
    return padded_review


# ---------------------------------------------------------------
# Function 3: Predict sentiment of a given review
# ---------------------------------------------------------------

def predict_sentiment(review):
    """
    Takes a text review, preprocesses it, and predicts sentiment.

    Output:
    - sentiment: 'Positive' or 'Negative'
    - prediction_score: a float between 0 and 1 (model confidence)
    """
    preprocessed_input = preprocess_text(review)  # Prepare review for model
    prediction = model.predict(preprocessed_input)  # Get prediction probability

    # If score > 0.5 → Positive review, else Negative
    sentiment = "Positive" if prediction[0][0] > 0.5 else "Negative"
    return sentiment, prediction[0][0]


# ---------------------------------------------------------------
# Streamlit Web App UI
# ---------------------------------------------------------------

# App Title
st.title('🎬 IMDB Movie Review Sentiment Analysis')
st.write('Enter a movie review to classify it as **Positive** or **Negative**.')

# Input box for user to type their movie review
user_input = st.text_area('Movie Review')

# Button to trigger prediction
if st.button('Classify'):
    # Preprocess the input text
    preprocessed_input = preprocess_text(user_input)

    # Model prediction
    prediction = model.predict(preprocessed_input)

    # Determine sentiment label
    sentiment = 'Positive' if prediction[0][0] > 0.5 else 'Negative'

    # Display output on the web app
    st.write(f'Sentiment: "{sentiment}"')
    st.write(f'Prediction Score: {prediction[0][0]}')

else:
    # Shown when user hasn’t clicked the button yet
    st.write("Please enter a movie review above and click **Classify**.")
