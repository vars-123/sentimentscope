import os
import sys
import pandas as pd
from bs4 import BeautifulSoup
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import confusion_matrix, classification_report
import pyfiglet
from termcolor import colored
from tabulate import tabulate
from tqdm import tqdm
import time
import emoji

# Download required NLTK data
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

# Configuration
DATASET_PATH = os.getenv('DATASET_PATH', 'data/Reviews.csv')
MAX_FEATURES = int(os.getenv('MAX_FEATURES', 5000))
NGRAM_RANGE = tuple(map(int, os.getenv('NGRAM_RANGE', '1,3').split(',')))
TEST_SIZE = float(os.getenv('TEST_SIZE', 0.20))
RANDOM_STATE = int(os.getenv('RANDOM_STATE', 42))


def print_with_emoji(text):
    """Handle emoji display compatibility."""
    try:
        print(emoji.emojize(text, language='alias'))
    except Exception:
        print(text)


def remove_html_tags(review):
    """Remove HTML tags from text."""
    soup = BeautifulSoup(review, 'lxml')
    return soup.get_text()


def remove_apostrophe(review):
    """Expand contractions in text."""
    replacements = {
        "won't": "will not",
        "can't": "can not",
        "n't": " not",
        "'re": " are",
        "'s": " is",
        "'d": " would",
        "'ll": " will",
        "'t": " not",
        "'ve": " have",
        "'m": " am"
    }
    for key, value in replacements.items():
        review = review.replace(key, value)
    return review


def remove_alphanumeric_words(review):
    """Remove words containing numbers."""
    return re.sub(r"\S*\d\S*", "", review).strip()


def remove_special_chars(review):
    """Remove special characters, keep only alphabets."""
    return re.sub('[^a-zA-Z]', ' ', review)


def score_partition(x):
    """Convert score to binary sentiment (0=negative, 1=positive)."""
    return 0 if x < 3 else 1


def clean_text(review):
    """Complete text cleaning pipeline."""
    review = remove_html_tags(review)
    review = remove_apostrophe(review)
    review = remove_alphanumeric_words(review)
    review = remove_special_chars(review)
    review = review.lower()
    review = review.split()
    lemmatizer = WordNetLemmatizer()
    review = [lemmatizer.lemmatize(word, pos='v') 
              for word in review if word not in set(stopwords.words('english'))]
    review = " ".join(review)
    return review


def load_dataset(path):
    """Load and preprocess dataset."""
    try:
        dataset = pd.read_csv(path, on_bad_lines='skip')
        dataset = dataset.drop_duplicates(
            subset=["UserId", "ProfileName", "Time", "Text"], 
            keep='first'
        )
        return dataset
    except FileNotFoundError:
        print(colored(f"Error: Dataset not found at {path}", 'red'))
        sys.exit(1)


def prepare_data(dataset):
    """Prepare features and labels."""
    actual_score = dataset['Score']
    positive_negative = actual_score.map(score_partition)
    dataset['Score'] = positive_negative

    corpus = []
    for _, row in dataset.iterrows():
        review = clean_text(row['Text'])
        corpus.append(review)

    vectorizer = CountVectorizer(
        ngram_range=NGRAM_RANGE, 
        max_features=MAX_FEATURES
    )
    X = vectorizer.fit_transform(corpus)
    # Convert sparse matrix to dense array for Naive Bayes
    X = X.toarray() if hasattr(X, 'toarray') else X
    y = dataset['Score'].values

    return X, y, vectorizer


def train_model(X, y):
    """Train Naive Bayes classifier."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    classifier = GaussianNB()

    print("Training the Naive Bayes classifier...")
    for _ in tqdm(range(100)):
        time.sleep(0.02)
    classifier.fit(X_train, y_train)

    return classifier, X_train, X_test, y_train, y_test


def evaluate_model(classifier, X_test, y_test):
    """Evaluate model performance."""
    y_pred = classifier.predict(X_test)

    cm = confusion_matrix(y_test, y_pred, labels=[0, 1])
    print(colored("\nConfusion Matrix:", "blue", attrs=["bold"]))
    print(tabulate(cm, headers=["Negative", "Positive"], tablefmt="fancy_grid"))

    print(colored("\nClassification Report:", "green", attrs=["bold"]))
    print(classification_report(y_test, y_pred, target_names=["Negative", "Positive"]))

    return y_pred


def cross_validate(classifier, X_train, y_train):
    """Perform cross-validation."""
    print(colored("\nCross-Validation Scores:", "magenta", attrs=["bold"]))
    scores = cross_val_score(classifier, X_train, y_train, cv=5)
    print("Scores:", scores)
    print("Mean Accuracy:", scores.mean())
    return scores


def display_ascii_art():
    """Display application title and art."""
    title = pyfiglet.figlet_format("Sentiment Analysis")
    print(colored(title, 'cyan'))


POSITIVE_ART = """
     _______
   .-       -.
  /           \\
 /             \\
|   O     O     |
|      ^        |
|    \___/      |
 \             /
  \           /
   `-.___.-'
"""

NEGATIVE_ART = """
     _______
   .-       -.
  /           \\
 /             \\
|   X     X     |
|      -        |
|    ______     |
|   /      \    |
 \             /
  \           /
   `-.___.-'
"""


def display_result(prediction):
    """Display sentiment result with ASCII art."""
    if prediction[0] == 1:
        print_with_emoji(colored(POSITIVE_ART, 'green'))
        print_with_emoji(colored(":smiley: Positive Review", 'green'))
    else:
        print_with_emoji(colored(NEGATIVE_ART, 'red'))
        print_with_emoji(colored(":disappointed: Negative Review", 'red'))


def predict_new_review(classifier, vectorizer):
    """Interactive sentiment prediction."""
    print_with_emoji(":rocket: Start typing reviews for sentiment analysis! Type 'stop' to exit.")
    
    while True:
        new_review = input(colored("\nEnter Review: ", "yellow", attrs=["bold"]))
        
        if new_review.strip().lower() == "stop":
            print_with_emoji(":wave: Exiting sentiment analysis. Goodbye!")
            break

        while not new_review.strip():
            print(colored("Invalid Review. Please enter a valid review.", "red"))
            new_review = input(colored("Enter Review: ", "yellow"))

        cleaned_review = clean_text(new_review)
        new_review_vector = vectorizer.transform([cleaned_review])
        new_review_vector = new_review_vector.toarray() if hasattr(new_review_vector, 'toarray') else new_review_vector
        prediction = classifier.predict(new_review_vector)

        display_result(prediction)


def main():
    """Main application entry point."""
    dataset = load_dataset(DATASET_PATH)
    X, y, vectorizer = prepare_data(dataset)
    classifier, X_train, X_test, y_train, y_test = train_model(X, y)
    evaluate_model(classifier, X_test, y_test)
    cross_validate(classifier, X_train, y_train)
    display_ascii_art()
    predict_new_review(classifier, vectorizer)


if __name__ == "__main__":
    main()
