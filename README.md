# AI Agricultural Advisory System

This repository contains the architecture and initial skeleton for an AI-powered Agricultural Advisory System tailored for farmers in India.

## System Architecture

The project is structured in a modular fashion to support future scale, incorporating NLP, voice processing, and predictive ML models for agriculture. 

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
