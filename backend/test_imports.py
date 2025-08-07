#!/usr/bin/env python3
"""
Test script to check if all required imports work
"""

print("Testing imports...")

try:
    from fastapi import FastAPI, UploadFile, File, Request
    print("✅ FastAPI imports successful")
except ImportError as e:
    print(f"❌ FastAPI import failed: {e}")

try:
    from fastapi.responses import StreamingResponse, JSONResponse
    print("✅ FastAPI responses imports successful")
except ImportError as e:
    print(f"❌ FastAPI responses import failed: {e}")

try:
    from fastapi.middleware.cors import CORSMiddleware
    print("✅ CORS middleware import successful")
except ImportError as e:
    print(f"❌ CORS middleware import failed: {e}")

try:
    from langchain_community.document_loaders import PyPDFLoader
    print("✅ PyPDFLoader import successful")
except ImportError as e:
    print(f"❌ PyPDFLoader import failed: {e}")

try:
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    print("✅ RecursiveCharacterTextSplitter import successful")
except ImportError as e:
    print(f"❌ RecursiveCharacterTextSplitter import failed: {e}")

try:
    from langchain_huggingface import HuggingFaceEmbeddings
    print("✅ HuggingFaceEmbeddings import successful")
except ImportError as e:
    print(f"❌ HuggingFaceEmbeddings import failed: {e}")

try:
    from langchain_community.vectorstores import Chroma
    print("✅ Chroma import successful")
except ImportError as e:
    print(f"❌ Chroma import failed: {e}")

try:
    from pydantic import BaseModel
    print("✅ Pydantic import successful")
except ImportError as e:
    print(f"❌ Pydantic import failed: {e}")

try:
    from dotenv import load_dotenv
    print("✅ python-dotenv import successful")
except ImportError as e:
    print(f"❌ python-dotenv import failed: {e}")

try:
    from openai import OpenAI
    print("✅ OpenAI import successful")
except ImportError as e:
    print(f"❌ OpenAI import failed: {e}")

try:
    import tempfile, os, re
    print("✅ Standard library imports successful")
except ImportError as e:
    print(f"❌ Standard library import failed: {e}")

print("\nImport test completed!")