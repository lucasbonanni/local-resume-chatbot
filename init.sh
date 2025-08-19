#!/bin/bash
# init.sh
# This script initializes the environment for the local RAG chatbot with Ollama.
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
# Ensure Ollama is installed and the necessary models are pulled.
ollama pull llama3
ollama pull nomic-embed-text
