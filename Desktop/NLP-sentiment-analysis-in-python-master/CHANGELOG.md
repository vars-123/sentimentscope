# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Deep learning model support (LSTM/Transformer)
- REST API endpoint using FastAPI
- Docker containerization
- Web interface using Flask

## [1.0.0] - 2024-01-15

### Added
- Initial release of SentimentScope
- Complete NLP pipeline implementation
- Text preprocessing with HTML removal, lemmatization, stopword removal
- N-gram feature extraction (unigrams, bigrams, trigrams)
- Gaussian Naive Bayes classifier
- 5-fold cross-validation
- Interactive CLI with visual feedback
- Confusion matrix and classification report
- Environment variable configuration
- Comprehensive documentation
- MIT License
- Contributing guidelines
- Code of conduct
- Security policy

### Changed
- Refactored monolithic script into modular structure
- Improved code organization and readability
- Added comprehensive docstrings
- Enhanced error handling

### Fixed
- Hardcoded paths replaced with environment variables
- Improved text preprocessing pipeline
- Fixed emoji compatibility issues

## [0.1.0] - 2024-01-01

### Added
- Basic sentiment analysis functionality
- Amazon Fine Food Reviews dataset support
- Simple text cleaning pipeline
- Naive Bayes classification
- Basic CLI interface

[Unreleased]: https://github.com/yourusername/sentimentscope/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/yourusername/sentimentscope/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/yourusername/sentimentscope/releases/tag/v0.1.0