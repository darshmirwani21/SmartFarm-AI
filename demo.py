#!/usr/bin/env python3
"""
Demo script for FarmLLM - Agricultural RAG System
This script demonstrates the core functionality without requiring API keys
"""

import sys
from pathlib import Path

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

def demo_knowledge_base():
    """Demonstrate the knowledge base functionality"""
    print("🌾 FarmLLM Demo - Knowledge Base")
    print("=" * 40)
    
    try:
        from knowledge_base import AgriculturalKnowledgeBase
        
        kb = AgriculturalKnowledgeBase()
        docs = kb.get_documents()
        
        print(f"✅ Loaded {len(docs)} agricultural knowledge documents")
        
        # Show categories
        categories = list(set(item["category"] for item in kb.knowledge_data))
        print(f"📚 Categories: {', '.join(categories)}")
        
        # Show a sample document
        print("\n📄 Sample Knowledge Item:")
        sample_doc = docs[0]
        print(f"Title: {sample_doc.metadata['title']}")
        print(f"Category: {sample_doc.metadata['category']}")
        print(f"Content: {sample_doc.page_content[:200]}...")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def demo_weather_service():
    """Demonstrate the weather service functionality"""
    print("\n🌤️ FarmLLM Demo - Weather Service")
    print("=" * 40)
    
    try:
        from weather_service import WeatherService
        
        weather = WeatherService()
        
        # Test with mock data
        mock_weather = weather._get_mock_weather_data()
        print(f"✅ Weather service working")
        print(f"🌡️ Temperature: {mock_weather['temperature']}°F")
        print(f"💧 Humidity: {mock_weather['humidity']}%")
        print(f"🌬️ Wind: {mock_weather['wind_speed']} mph")
        print(f"☁️ Conditions: {mock_weather['description']}")
        
        # Test agricultural advice
        advice = weather._generate_agricultural_advice(mock_weather, {"forecast": []})
        if advice:
            print(f"\n🌾 Agricultural Advice:")
            for item in advice:
                print(f"  • {item}")
        else:
            print("ℹ️ No specific agricultural advice for current conditions")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def demo_rag_system():
    """Demonstrate the RAG system functionality"""
    print("\n🤖 FarmLLM Demo - RAG System")
    print("=" * 40)
    
    try:
        from rag_system import FarmRAGSystem
        from knowledge_base import AgriculturalKnowledgeBase
        
        # Initialize RAG system
        rag = FarmRAGSystem()
        print("✅ RAG system initialized")
        
        # Load knowledge base
        kb = AgriculturalKnowledgeBase()
        docs = kb.get_documents()
        rag.add_documents(docs)
        print(f"✅ Loaded {len(docs)} documents into RAG system")
        
        # Test similarity search
        print("\n🔍 Testing similarity search...")
        similar_docs = rag.get_similar_documents("tomato growing", k=3)
        print(f"✅ Found {len(similar_docs)} similar documents for 'tomato growing'")
        
        for i, doc in enumerate(similar_docs, 1):
            print(f"  {i}. {doc['metadata'].get('title', 'Unknown')}")
            print(f"     {doc['content'][:100]}...")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def demo_without_api_keys():
    """Run demo without requiring API keys"""
    print("🌾 FarmLLM - Agricultural RAG System Demo")
    print("=" * 50)
    print("This demo shows the core functionality without requiring API keys.")
    print("For full functionality, you'll need to set up your OpenAI API key.\n")
    
    demos = [
        ("Knowledge Base", demo_knowledge_base),
        ("Weather Service", demo_weather_service),
        ("RAG System", demo_rag_system)
    ]
    
    passed = 0
    total = len(demos)
    
    for name, demo_func in demos:
        print(f"\n{'='*20} {name} {'='*20}")
        if demo_func():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"📊 Demo Results: {passed}/{total} demos passed")
    
    if passed == total:
        print("🎉 All demos passed! The system is working correctly.")
        print("\n📋 To use the full system:")
        print("1. Get an OpenAI API key from: https://platform.openai.com/api-keys")
        print("2. Update the .env file with your API key")
        print("3. Run: python main.py (for API server)")
        print("4. Run: streamlit run streamlit_app.py (for web interface)")
    else:
        print("❌ Some demos failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(demo_without_api_keys())
