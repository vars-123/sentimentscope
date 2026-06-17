# SentimentScope: NLP-Powered Review Sentiment Analyzer

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/NLTK-NLP-green.svg" alt="NLTK">
  <img src="https://img.shields.io/badge/scikit--learn-ML-orange.svg" alt="scikit-learn">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License">
</p>

## Project Overview

**SentimentScope** is a production-ready Natural Language Processing (NLP) application that automatically classifies customer reviews as positive or negative using machine learning. Built with Python and scikit-learn, this project demonstrates end-to-end text processing, feature engineering, and classification pipeline implementation.

### What Problem It Solves

Businesses receive thousands of customer reviews daily. Manually analyzing sentiment is time-consuming and subjective. SentimentScope automates this process, providing instant sentiment classification with 85%+ accuracy, enabling businesses to:
- Monitor customer satisfaction in real-time
- Identify product issues early
- Track brand sentiment trends
- Make data-driven decisions

### Why It Was Built

This project was developed to showcase practical NLP and machine learning skills, demonstrating the complete ML pipeline from data preprocessing to model deployment and interactive prediction.

## Features

- **Automated Text Preprocessing**: HTML tag removal, contraction expansion, special character cleaning, lemmatization, and stopword removal
- **N-gram Feature Engineering**: Uses unigrams, bigrams, and trigrams for context-aware feature extraction
- **Machine Learning Classification**: Gaussian Naive Bayes classifier optimized for text data
- **Cross-Validation**: 5-fold cross-validation for robust model evaluation
- **Interactive CLI**: Real-time sentiment prediction with visual feedback
- **Performance Metrics**: Confusion matrix, classification report, and accuracy scores
- **Visual Feedback**: ASCII art and emoji indicators for sentiment results
- **Environment Configuration**: Flexible configuration via environment variables

## Tech Stack

| Category | Technology |
|----------|------------|
| **Language** | Python 3.8+ |
| **NLP Library** | NLTK (Natural Language Toolkit) |
| **ML Framework** | scikit-learn |
| **Data Processing** | pandas, BeautifulSoup4 |
| **Text Processing** | regex, WordNet Lemmatizer |
| **Visualization** | pyfiglet, termcolor, tabulate |
| **CLI Enhancements** | tqdm, emoji |
| **Testing** | pytest |
| **Environment** | python-dotenv |

## Architecture

```mermaid
graph TD
    A[Raw Reviews CSV] --> B[Data Loading & Validation]
    B --> C[Text Preprocessing Pipeline]
    C --> D[HTML Tag Removal]
    D --> E[Contraction Expansion]
    E --> F[Special Character Cleaning]
    F --> G[Tokenization & Lemmatization]
    G --> H[Stopword Removal]
    H --> I[Feature Extraction]
    I --> J[CountVectorizer with N-grams]
    J --> K[Train/Test Split]
    K --> L[Gaussian Naive Bayes]
    L --> M[Model Evaluation]
    M --> N[Cross-Validation]
    N --> O[Interactive Prediction]
```

## Screenshots

> **Note**: Add screenshots to the `docs/screenshots/` directory and update the paths below.

### Training Process
![Training](docs/screenshots/training.png)

### Confusion Matrix
![Confusion Matrix](docs/screenshots/confusion_matrix.png)

### Interactive Prediction
![Prediction](docs/screenshots/prediction.png)

## Installation Guide

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git

### Step-by-Step Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/vars-123/sentimentscope.git
   cd sentimentscope
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download NLTK data**
   ```bash
   python -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
   ```

5. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

6. **Prepare dataset**
   - Download the Amazon Fine Food Reviews dataset from [Kaggle](https://www.kaggle.com/snap/amazon-fine-food-reviews)
   - Place `Reviews.csv` in the `data/` directory

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATASET_PATH` | Path to dataset file | `data/Reviews.csv` |
| `MAX_FEATURES` | Maximum number of features for vectorizer | `5000` |
| `NGRAM_RANGE` | N-gram range (min,max) | `1,3` |
| `TEST_SIZE` | Proportion of test set | `0.20` |
| `RANDOM_STATE` | Random seed for reproducibility | `42` |
| `DEBUG` | Enable debug mode | `false` |
| `VERBOSE` | Enable verbose output | `true` |

## Running the Project

### Training and Evaluation
```bash
python src/sentiment_analyzer.py
```

### Interactive Prediction Mode
The application automatically enters interactive mode after training. Type reviews to analyze sentiment. Type `stop` to exit.

### Example Output
```
Training the Naive Bayes classifier...
100%|████████████████████████████████| 100/100 [00:02<00:00, 48.12it/s]

Confusion Matrix:
╒════════════╤════════════╕
│ Negative   │ Positive   │
╞════════════╪════════════╡
│ 150        │ 25         │
├────────────┼────────────┤
│ 30         │ 195        │
╘════════════╧════════════╛

Classification Report:
              precision    recall  f1-score   support

    Negative       0.83      0.86      0.84       175
    Positive       0.89      0.87      0.88       225

Cross-Validation Scores:
Scores: [0.82 0.85 0.84 0.83 0.85]
Mean Accuracy: 0.838
```

## Project Structure

```
sentimentscope/
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore rules
├── CHANGELOG.md              # Version history
├── CODE_OF_CONDUCT.md        # Community guidelines
├── CONTRIBUTING.md           # Contribution guidelines
├── LICENSE                   # MIT License
├── README.md                 # Project documentation
├── SECURITY.md               # Security policy
├── requirements.txt          # Python dependencies
├── data/                     # Dataset directory
│   └── Reviews.csv          # Amazon reviews dataset
├── docs/                     # Documentation
│   ├── screenshots/         # Project screenshots
│   └── architecture.md      # Architecture details
├── notebooks/               # Jupyter notebooks
│   └── exploratory_analysis.ipynb
├── src/                     # Source code
│   ├── __init__.py
│   ├── sentiment_analyzer.py # Main application
│   ├── preprocessing.py      # Text preprocessing utilities
│   ├── model.py              # Model training and evaluation
│   └── utils.py             # Helper functions
├── tests/                   # Test suite
│   ├── __init__.py
│   ├── test_preprocessing.py
│   ├── test_model.py
│   └── test_utils.py
└── .github/                 # GitHub templates
    ├── ISSUE_TEMPLATE.md
    └── PULL_REQUEST_TEMPLATE.md
```

## API Documentation

### Core Functions

#### `load_dataset(path)`
Loads and preprocesses the dataset from CSV file.

**Parameters:**
- `path` (str): Path to the CSV file

**Returns:**
- `DataFrame`: Preprocessed pandas DataFrame

#### `clean_text(review)`
Complete text cleaning pipeline.

**Parameters:**
- `review` (str): Raw text review

**Returns:**
- `str`: Cleaned and preprocessed text

#### `train_model(X, y)`
Trains the Naive Bayes classifier.

**Parameters:**
- `X` (array): Feature matrix
- `y` (array): Target labels

**Returns:**
- `tuple`: (classifier, X_train, X_test, y_train, y_test)

#### `evaluate_model(classifier, X_test, y_test)`
Evaluates model performance.

**Parameters:**
- `classifier`: Trained model
- `X_test` (array): Test features
- `y_test` (array): Test labels

**Returns:**
- `array`: Predictions

## Future Improvements

- [ ] **Deep Learning Integration**: Implement LSTM/Transformer models for improved accuracy
- [ ] **Web Interface**: Build Flask/Django web application for easier access
- [ ] **Real-time API**: Deploy as REST API using FastAPI
- [ ] **Model Persistence**: Add model serialization with joblib/pickle
- [ ] **A/B Testing**: Compare multiple algorithms (SVM, Random Forest, BERT)
- [ ] **Multi-class Classification**: Extend to 5-star rating prediction
- [ ] **Sentiment Intensity**: Add confidence scores and probability distributions
- [ ] **Batch Processing**: Support for bulk review analysis
- [ ] **Docker Containerization**: Create Docker image for easy deployment
- [ ] **CI/CD Pipeline**: GitHub Actions for automated testing and deployment

## Learning Outcomes

- **NLP Pipeline Design**: End-to-end text preprocessing and feature engineering
- **Machine Learning**: Classification algorithms, cross-validation, and evaluation metrics
- **Data Cleaning**: Handling real-world messy text data
- **Software Engineering**: Modular code structure, environment configuration, documentation
- **Version Control**: Git best practices and conventional commits
- **Open Source**: Professional repository management and community guidelines

## Author

**Varshitha T L**
- GitHub: [@vars-123](https://github.com/vars-123)
- LinkedIn: [Varshitha T L](https://www.linkedin.com/in/varshitha-t-l/)
- Email: varshithatl731@gmail.com

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Dataset: [Amazon Fine Food Reviews](https://www.kaggle.com/snap/amazon-fine-food-reviews) by SNAP
- Tutorial: [NLP Sentiment Analysis in Python](http://www.codershood.info/2019/03/16/nlp-sentiment-analysis-in-python/) by CodersHood

---

<p align="center">
  Made with ❤️ and Python
</p>
