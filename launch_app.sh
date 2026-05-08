#!/bin/bash
# Employee Benefits Marketplace - Unix/Linux/macOS Launch Script

cd "$(dirname "$0")"

echo "Installing dependencies..."
python3 -m pip install -r requirements.txt -q

echo "Starting Employee Benefits Marketplace Application..."
python3 main.py
