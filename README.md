# AI Farmer Query Support 🌱

An AI-powered agricultural support system designed to help farmers get quick and accessible solutions for crop, soil, fertilizer, and farming-related queries using NLP, Machine Learning, and voice processing technologies.

## System Architecture

## Features
- AI-powered farmer query assistance
- Crop recommendation system
- Voice processing support
- Predictive ML models
- User-friendly web interface
- Weather and agriculture insights
### Modules
- **api_backend**: FastAPI-based REST API serving the core functionalities.
- **config**: Configuration files for API keys, model paths, etc.
- **data**: Scripts for data collection, cleaning, feature engineering, and weather fetching.
- **datasets**: Directory for raw and processed datasets.
- **documentation**: Project documentation.
- **frontend_interface**: Web interface for farmers.
- **models**: Machine learning models (crop recommendation, yield prediction).
- **nlp**: Natural language processing tools (intent detection, entity extraction, text generation).
- **pipelines**: End-to-end processing pipelines.
- **recommendation_engine**: Logic for data-driven agricultural recommendations.
- **tests**: Unit and integration tests.
- **utils**: Shared utility functions and helpers.
- **voice_processing**: Speech-to-text (Telugu voice input) and text-to-speech output.

## Future Roadmap
- Implement Telugu voice processing (Speech-to-Text and Text-to-Speech).
- Train/Integrate ML models for crop and yield predictions.
- Set up FAISS vector database for retrieval-augmented generation (RAG).
