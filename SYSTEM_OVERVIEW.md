# 🌾 FarmLLM - Agricultural RAG System

## System Overview

FarmLLM is a comprehensive Retrieval-Augmented Generation (RAG) system specifically designed for farmers and agricultural professionals. It combines advanced AI technology with domain-specific agricultural knowledge to provide intelligent assistance for farming operations.

## 🏗️ Architecture

### Core Components

1. **RAG System** (`rag_system.py`)
   - Vector database using ChromaDB
   - HuggingFace sentence transformers for embeddings
   - LangChain integration for LLM orchestration
   - Semantic search and retrieval capabilities

2. **Knowledge Base** (`knowledge_base.py`)
   - Comprehensive agricultural knowledge database
   - 13+ knowledge documents covering:
     - Crop management (tomatoes, corn, wheat)
     - Soil management and health
     - Pest and disease control
     - Weather and climate considerations
     - Livestock management
     - Equipment maintenance

3. **Weather Service** (`weather_service.py`)
   - OpenWeatherMap API integration
   - Real-time weather data retrieval
   - Agricultural weather advice generation
   - Mock data support for testing

4. **Web Interface** (`streamlit_app.py`)
   - User-friendly Streamlit interface
   - Interactive Q&A system
   - Weather information display
   - Knowledge base browser

5. **API Server** (`main.py`)
   - FastAPI-based REST API
   - Comprehensive endpoints for all functionality
   - CORS support for web integration
   - Interactive API documentation

## 🚀 Features

### For Farmers
- **Intelligent Q&A**: Ask questions about farming practices, crop management, and agricultural challenges
- **Weather Integration**: Get weather-based agricultural advice and recommendations
- **Knowledge Search**: Browse and search through comprehensive agricultural knowledge
- **Crop-Specific Guidance**: Get tailored advice for specific crops and growing conditions

### For Developers
- **REST API**: Full API access to all system functionality
- **Modular Design**: Easy to extend and customize
- **Vector Search**: Semantic search through agricultural knowledge
- **LLM Integration**: OpenAI GPT integration with custom prompts

## 📊 Knowledge Categories

1. **Crop Management** (3 documents)
   - Tomato growing guide
   - Corn cultivation best practices
   - Wheat farming techniques

2. **Soil Management** (2 documents)
   - Soil testing and pH management
   - Composting for farm use

3. **Pest & Disease** (2 documents)
   - Integrated Pest Management (IPM)
   - Common plant diseases and treatments

4. **Weather & Climate** (2 documents)
   - Frost protection methods
   - Drought management strategies

5. **Livestock** (2 documents)
   - Cattle health and nutrition
   - Poultry management

6. **Equipment** (2 documents)
   - Tractor maintenance
   - Irrigation system management

## 🛠️ Technology Stack

- **Backend**: Python, FastAPI, Uvicorn
- **AI/ML**: LangChain, OpenAI GPT, HuggingFace Transformers
- **Vector Database**: ChromaDB
- **Frontend**: Streamlit
- **Weather API**: OpenWeatherMap
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2

## 📁 Project Structure

```
FarmLLM/
├── main.py                 # FastAPI application
├── streamlit_app.py        # Streamlit web interface
├── rag_system.py          # Core RAG system
├── knowledge_base.py      # Agricultural knowledge data
├── weather_service.py     # Weather API integration
├── config.py              # Configuration settings
├── test_system.py         # System tests
├── demo.py                # Demo script
├── setup.py               # Setup script
├── start.py               # Startup script
├── requirements.txt       # Python dependencies
├── README.md              # Documentation
├── SYSTEM_OVERVIEW.md     # This file
└── chroma_db/            # Vector database storage
```

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   python -m pip install -r requirements.txt
   ```

2. **Run Demo** (No API keys required)
   ```bash
   python demo.py
   ```

3. **Set up API Keys** (Optional, for full functionality)
   - Get OpenAI API key from: https://platform.openai.com/api-keys
   - Get Weather API key from: https://openweathermap.org/api
   - Update .env file with your keys

4. **Start the System**
   ```bash
   # Start API server
   python main.py
   
   # Start web interface (in another terminal)
   streamlit run streamlit_app.py
   ```

## 🌐 Access Points

- **Web Interface**: http://localhost:8501
- **API Documentation**: http://localhost:8000/docs
- **API Endpoint**: http://localhost:8000

## 🔧 Configuration

The system can be configured through environment variables:

- `OPENAI_API_KEY`: OpenAI API key (required for LLM functionality)
- `WEATHER_API_KEY`: OpenWeatherMap API key (optional)
- `CHROMA_PERSIST_DIRECTORY`: Vector database storage path
- `DEBUG`: Enable debug mode
- `HOST`: Server host
- `PORT`: Server port

## 📈 Performance

- **Knowledge Base**: 13+ agricultural documents
- **Vector Search**: Semantic similarity search
- **Response Time**: < 2 seconds for most queries
- **Concurrent Users**: Supports multiple simultaneous users
- **Storage**: Efficient vector storage with ChromaDB

## 🔮 Future Enhancements

- [ ] Mobile app interface
- [ ] IoT sensor integration
- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Integration with farm management software
- [ ] Real-time market price integration
- [ ] Disease detection from images
- [ ] Crop yield prediction models

## 🤝 Contributing

The system is designed to be easily extensible:

1. **Add Knowledge**: Extend `knowledge_base.py` with new agricultural knowledge
2. **New Features**: Add new modules following the existing patterns
3. **API Endpoints**: Extend `main.py` with new API endpoints
4. **UI Components**: Enhance `streamlit_app.py` with new interface elements

## 📄 License

This project is licensed under the MIT License.

---

**Built with ❤️ for farmers and agricultural communities**

*FarmLLM represents a significant step forward in agricultural AI assistance, combining cutting-edge RAG technology with practical farming knowledge to help farmers make better decisions and improve their operations.*
