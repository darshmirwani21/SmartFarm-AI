#!/usr/bin/env python3
"""
Test script for FarmLLM system
"""

import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

def test_imports():
    """Test if all modules can be imported"""
    print("🔄 Testing imports...")
    
    try:
        from rag_system import FarmRAGSystem
        print("RAG system imported successfully")
    except Exception as e:
        print(f" RAG system import failed: {e}")
        return False
    
    try:
        from knowledge_base import AgriculturalKnowledgeBase
        print(" Knowledge base imported successfully")
    except Exception as e:
        print(f" Knowledge base import failed: {e}")
        return False
    
    try:
        from weather_service import WeatherService
        print(" Weather service imported successfully")
    except Exception as e:
        print(f" Weather service import failed: {e}")
        return False
    
    try:
        from config import Config
        print(" Config imported successfully")
    except Exception as e:
        print(f" Config import failed: {e}")
        return False
    
    return True

def test_knowledge_base():
    """Test knowledge base functionality"""
    print("\nTesting knowledge base...")
    
    try:
        from knowledge_base import AgriculturalKnowledgeBase
        kb = AgriculturalKnowledgeBase()
        
        # Test getting documents
        docs = kb.get_documents()
        print(f" Loaded {len(docs)} knowledge documents")
        
        # Test category filtering
        crop_docs = kb.get_knowledge_by_category("crop_management")
        print(f" Found {len(crop_docs)} crop management documents")
        
        # Test crop-specific knowledge
        tomato_docs = kb.get_crop_specific_knowledge("tomato")
        print(f" Found {len(tomato_docs)} tomato-specific documents")
        
        return True
    except Exception as e:
        print(f" Knowledge base test failed: {e}")
        return False

def test_weather_service():
    """Test weather service functionality"""
    print("\n Testing weather service...")
    
    try:
        from weather_service import WeatherService
        weather = WeatherService()
        
        # Test with mock data (no API key required)
        mock_weather = weather._get_mock_weather_data()
        print(f" Weather service working (mock data: {mock_weather['temperature']}°F)")
        
        # Test agricultural advice generation
        advice = weather._generate_agricultural_advice(mock_weather, {"forecast": []})
        print(f" Generated {len(advice)} agricultural advice items")
        
        return True
    except Exception as e:
        print(f" Weather service test failed: {e}")
        return False

def test_rag_system():
    """Test RAG system functionality"""
    print("\n Testing RAG system...")
    
    try:
        from rag_system import FarmRAGSystem
        from knowledge_base import AgriculturalKnowledgeBase
        
        # Initialize RAG system
        rag = FarmRAGSystem()
        print(" RAG system initialized")
        
        # Load knowledge base
        kb = AgriculturalKnowledgeBase()
        docs = kb.get_documents()
        rag.add_documents(docs)
        print(f" Added {len(docs)} documents to RAG system")
        
        # Test similarity search
        similar_docs = rag.get_similar_documents("tomato growing", k=3)
        print(f" Found {len(similar_docs)} similar documents for 'tomato growing'")
        
        return True
    except Exception as e:
        print(f" RAG system test failed: {e}")
        return False

def test_config():
    """Test configuration"""
    print("\n Testing configuration...")
    
    try:
        from config import Config
        config = Config()
        
        print(f" Debug mode: {config.DEBUG}")
        print(f" Host: {config.HOST}")
        print(f" Port: {config.PORT}")
        print(f" Embedding model: {config.EMBEDDING_MODEL}")
        print(f" LLM model: {config.LLM_MODEL}")
        
        return True
    except Exception as e:
        print(f" Config test failed: {e}")
        return False

def main():
    """Run all tests"""
    print(" FarmLLM System Test")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_config,
        test_knowledge_base,
        test_weather_service,
        test_rag_system
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 40)
    print(f" Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! System is ready to use.")
        print("\n📋 Next steps:")
        print("1. Set up your API keys in .env file")
        print("2. Run: python main.py")
        print("3. Run: streamlit run streamlit_app.py")
    else:
        print(" Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
