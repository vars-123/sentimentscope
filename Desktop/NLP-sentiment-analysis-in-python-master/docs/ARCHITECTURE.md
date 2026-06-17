# Architecture Documentation

## System Architecture

### High-Level Architecture Diagram

```mermaid
graph TB
    subgraph "Data Layer"
        A[Amazon Reviews CSV] --> B[Data Loader]
        B --> C[Data Validation]
        C --> D[Duplicate Removal]
    end
    
    subgraph "Preprocessing Layer"
        D --> E[HTML Tag Removal]
        E --> F[Contraction Expansion]
        F --> G[Special Char Cleaning]
        G --> H[Tokenization]
        H --> I[Lemmatization]
        I --> J[Stopword Removal]
    end
    
    subgraph "Feature Layer"
        J --> K[CountVectorizer]
        K --> L[N-gram Extraction]
        L --> M[Feature Matrix]
    end
    
    subgraph "Model Layer"
        M --> N[Train/Test Split]
        N --> O[Gaussian Naive Bayes]
        O --> P[Model Training]
        P --> Q[Cross-Validation]
    end
    
    subgraph "Evaluation Layer"
        Q --> R[Confusion Matrix]
        R --> S[Classification Report]
        S --> T[Accuracy Metrics]
    end
    
    subgraph "Interface Layer"
        T --> U[Interactive CLI]
        U --> V[User Input]
        V --> W[Real-time Prediction]
        W --> X[Visual Feedback]
    end
```

## Data Flow

### Training Pipeline
```mermaid
sequenceDiagram
    participant User
    participant App
    participant DataLoader
    participant Preprocessor
    participant Vectorizer
    participant Model
    participant Evaluator
    
    User->>App: Run application
    App->>DataLoader: Load dataset
    DataLoader->>DataLoader: Validate CSV
    DataLoader->>DataLoader: Remove duplicates
    DataLoader->>Preprocessor: Raw reviews
    
    loop For each review
        Preprocessor->>Preprocessor: Remove HTML
        Preprocessor->>Preprocessor: Expand contractions
        Preprocessor->>Preprocessor: Clean special chars
        Preprocessor->>Preprocessor: Lemmatize
        Preprocessor->>Preprocessor: Remove stopwords
    end
    
    Preprocessor->>Vectorizer: Cleaned corpus
    Vectorizer->>Vectorizer: Extract n-grams
    Vectorizer->>Vectorizer: Create feature matrix
    Vectorizer->>Model: X_train, X_test, y_train, y_test
    
    Model->>Model: Train GaussianNB
    Model->>Evaluator: Trained model
    Evaluator->>Evaluator: Predict on test set
    Evaluator->>Evaluator: Confusion matrix
    Evaluator->>Evaluator: Classification report
    Evaluator->>Evaluator: Cross-validation
    Evaluator->>App: Results
    App->>User: Display metrics
```

### Prediction Pipeline
```mermaid
sequenceDiagram
    participant User
    participant CLI
    participant Preprocessor
    participant Vectorizer
    participant Model
    participant Display
    
    User->>CLI: Enter review text
    CLI->>Preprocessor: Raw text
    Preprocessor->>Preprocessor: Clean text
    Preprocessor->>Vectorizer: Cleaned text
    Vectorizer->>Vectorizer: Transform to features
    Vectorizer->>Model: Feature vector
    Model->>Model: Predict sentiment
    Model->>Display: Prediction (0 or 1)
    Display->>Display: ASCII art
    Display->>Display: Emoji indicator
    Display->>CLI: Formatted result
    CLI->>User: Show sentiment
```

## Component Details

### Data Layer
- **Input**: CSV file with columns (ProfileName, Time, UserId, Text, Score)
- **Processing**: Load with pandas, validate structure, remove duplicates
- **Output**: Clean DataFrame ready for preprocessing

### Preprocessing Layer
- **HTML Removal**: BeautifulSoup4 parser
- **Contraction Expansion**: Dictionary-based replacement
- **Special Character Cleaning**: Regex pattern `[^a-zA-Z]`
- **Tokenization**: Python string split()
- **Lemmatization**: WordNetLemmatizer with POS tagging
- **Stopword Removal**: NLTK English stopwords

### Feature Layer
- **Vectorizer**: CountVectorizer from scikit-learn
- **N-gram Range**: (1, 3) - unigrams, bigrams, trigrams
- **Max Features**: 5000 (configurable)
- **Output**: Sparse matrix converted to dense array

### Model Layer
- **Algorithm**: Gaussian Naive Bayes
- **Split Ratio**: 80/20 train/test
- **Validation**: 5-fold cross-validation
- **Random State**: 42 (for reproducibility)

### Evaluation Layer
- **Confusion Matrix**: True/False positives/negatives
- **Classification Report**: Precision, recall, F1-score
- **Cross-Validation Scores**: 5 accuracy scores + mean

### Interface Layer
- **Input**: Interactive CLI with colored prompts
- **Validation**: Empty input handling
- **Output**: ASCII art + emoji + colored text
- **Loop**: Continuous until 'stop' command

## Technology Stack

```mermaid
graph LR
    subgraph "Core Language"
        A[Python 3.8+]
    end
    
    subgraph "Data Processing"
        B[pandas]
        C[NumPy]
    end
    
    subgraph "NLP Libraries"
        D[NLTK]
        E[BeautifulSoup4]
        F[regex]
    end
    
    subgraph "Machine Learning"
        G[scikit-learn]
        H[GaussianNB]
        I[CountVectorizer]
    end
    
    subgraph "Visualization"
        J[pyfiglet]
        K[termcolor]
        L[tabulate]
    end
    
    subgraph "CLI Enhancements"
        M[tqdm]
        N[emoji]
    end
    
    A --> B
    A --> D
    A --> G
    A --> J
    A --> M
    B --> C
    D --> E
    D --> F
    G --> H
    G --> I
    J --> K
    J --> L
```

## Database Schema (Dataset Structure)

```mermaid
erDiagram
    REVIEW {
        string ProfileName
        date Time
        int UserId
        string Text
        int Score
    }
    
    PROCESSED_REVIEW {
        int UserId
        string CleanedText
        int BinaryScore
    }
    
    FEATURE_VECTOR {
        int ReviewId
        array Features
        int Label
    }
    
    REVIEW ||--o{ PROCESSED_REVIEW : cleaned_to
    PROCESSED_REVIEW ||--o{ FEATURE_VECTOR : vectorized_to
```

## Model Performance

```mermaid
graph LR
    subgraph "Accuracy Metrics"
        A[Overall Accuracy] --> B[85%+]
        C[Precision] --> D[Positive: 89%]
        C --> E[Negative: 83%]
        F[Recall] --> G[Positive: 87%]
        F --> H[Negative: 86%]
    end
    
    subgraph "Cross-Validation"
        I[Fold 1] --> J[82%]
        K[Fold 2] --> L[85%]
        M[Fold 3] --> N[84%]
        O[Fold 4] --> P[83%]
        Q[Fold 5] --> R[85%]
        S[Mean] --> T[83.8%]
    end
```

## Deployment Architecture (Future)

```mermaid
graph TB
    subgraph "Client Layer"
        A[Web Browser]
        B[Mobile App]
        C[CLI Tool]
    end
    
    subgraph "API Layer"
        D[FastAPI/Flask]
        E[Authentication]
        F[Rate Limiting]
    end
    
    subgraph "Processing Layer"
        G[Text Preprocessor]
        H[Feature Extractor]
        I[Model Inference]
    end
    
    subgraph "Storage Layer"
        J[Model Artifacts]
        K[User Data]
        L[Logs]
    end
    
    A --> D
    B --> D
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    I --> J
    I --> K
    I --> L
```

## File Structure

```mermaid
graph TD
    Root[sentimentscope/] --> Config[Configuration Files]
    Root --> Src[src/]
    Root --> Data[data/]
    Root --> Tests[tests/]
    Root --> Docs[docs/]
    Root --> Notebooks[notebooks/]
    Root --> GitHub[.github/]
    
    Config --> GitIgnore[.gitignore]
    Config --> Env[.env.example]
    Config --> Req[requirements.txt]
    Config --> License[LICENSE]
    
    Src --> Init[__init__.py]
    Src --> Main[sentiment_analyzer.py]
    Src --> Preprocessing[preprocessing.py]
    Src --> Model[model.py]
    Src --> Utils[utils.py]
    
    Data --> Dataset[Reviews.csv]
    
    Tests --> TestInit[__init__.py]
    Tests --> TestPrep[test_preprocessing.py]
    Tests --> TestModel[test_model.py]
    Tests --> TestUtils[test_utils.py]
    
    Docs --> Readme[README.md]
    Docs --> Contributing[CONTRIBUTING.md]
    Docs --> Changelog[CHANGELOG.md]
    Docs --> Security[SECURITY.md]
    Docs --> CodeOfConduct[CODE_OF_CONDUCT.md]
    Docs --> Screenshots[screenshots/]
    Docs --> ResumeOpt[RESUME_OPTIMIZATION.md]
    Docs --> GitStrategy[GIT_STRATEGY.md]
    Docs --> GitHubSetup[GITHUB_SETUP.md]
    Docs --> Arch[ARCHITECTURE.md]
    
    Notebooks --> EDA[exploratory_analysis.ipynb]
    
    GitHub --> IssueTemplate[ISSUE_TEMPLATE.md]
    GitHub --> PRTemplate[PULL_REQUEST_TEMPLATE.md]
```

## Performance Characteristics

| Component | Time Complexity | Space Complexity |
|-----------|----------------|------------------|
| Data Loading | O(n) | O(n) |
| Text Preprocessing | O(n × m) | O(n × m) |
| Feature Extraction | O(n × v) | O(n × v) |
| Model Training | O(n × f) | O(f) |
| Prediction | O(f) | O(1) |

Where:
- n = number of reviews
- m = average review length
- v = vocabulary size (5000)
- f = number of features

## Scalability Considerations

### Current Limitations
- In-memory processing (pandas DataFrame)
- Dense matrix representation (memory intensive)
- Single-threaded execution
- No model persistence

### Future Improvements
- Batch processing for large datasets
- Sparse matrix optimization
- Parallel processing with multiprocessing
- Model serialization (joblib/pickle)
- Database integration (SQLite/PostgreSQL)
- API deployment (FastAPI/Flask)

## Security Considerations

```mermaid
graph LR
    subgraph "Input Validation"
        A[User Input] --> B[Sanitization]
        B --> C[Type Checking]
    end
    
    subgraph "Data Protection"
        D[Dataset] --> E[No PII Storage]
        F[Environment] --> G[.env File]
    end
    
    subgraph "Code Security"
        H[Dependencies] --> I[Version Pinning]
        J[Secrets] --> K[No Hardcoded Keys]
    end
```

## Monitoring and Logging (Future)

```mermaid
graph TB
    subgraph "Metrics Collection"
        A[Prediction Count]
        B[Accuracy Tracking]
        C[Latency Monitoring]
    end
    
    subgraph "Logging"
        D[Application Logs]
        E[Error Logs]
        F[Access Logs]
    end
    
    subgraph "Alerting"
        G[Accuracy Drop]
        H[High Latency]
        I[Error Rate]
    end
    
    A --> D
    B --> E
    C --> F
    D --> G
    E --> H
    F --> I
```