# 🌾 FarmLLM - Agricultural RAG System

A powerful Retrieval-Augmented Generation (RAG) system specifically designed for farmers, providing AI-powered agricultural advice, weather integration, and comprehensive farming knowledge.

## 🚀 Features

- **RAG-Powered Q&A**: Ask questions about farming, crops, livestock, and agricultural practices
- **Weather Integration**: Get real-time weather data and agricultural advice based on current conditions
- **Comprehensive Knowledge Base**: Covers crop management, soil health, pest control, livestock care, and more
- **Web Interface**: User-friendly Streamlit interface for easy interaction
- **REST API**: Full API for integration with other systems
- **Vector Search**: Semantic search through agricultural knowledge using embeddings

## 🛠️ Technology Stack

- **Backend**: FastAPI, Python
- **RAG System**: LangChain, ChromaDB, OpenAI GPT
- **Embeddings**: HuggingFace Sentence Transformers
- **Frontend**: Streamlit
- **Weather API**: OpenWeatherMap
- **Vector Database**: ChromaDB

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key
- OpenWeatherMap API key (optional, for weather features)

## 🚀 Quick Start

### 1. Clone and Setup

```bash
git clone <repository-url>
cd FarmLLM
python setup.py
```

### 2. Configure API Keys

Edit the `.env` file and add your API keys:

```env
OPENAI_API_KEY=your_openai_api_key_here
WEATHER_API_KEY=your_weather_api_key_here
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Start the Services

**Start the FastAPI server:**
```bash
python main.py
```

**Start the Streamlit interface (in another terminal):**
```bash
streamlit run streamlit_app.py
```

### 5. Access the Application

- **Web Interface**: http://localhost:8501
- **API Documentation**: http://localhost:8000/docs
- **API Endpoint**: http://localhost:8000

## 📚 Usage

### Web Interface

1. Open http://localhost:8501 in your browser
2. Navigate through different sections:
   - **Ask Questions**: Query the AI about farming topics
   - **Weather & Climate**: Get weather-based agricultural advice
   - **Knowledge Base**: Browse agricultural knowledge by category
   - **System Stats**: View system statistics

### API Usage

#### Query the RAG System

```bash
curl -X POST "http://localhost:8000/query" \
     -H "Content-Type: application/json" \
     -d '{"question": "How do I grow tomatoes?", "include_sources": true}'
```

#### Get Weather Advice

```bash
curl -X POST "http://localhost:8000/weather" \
     -H "Content-Type: application/json" \
     -d '{"latitude": 40.7128, "longitude": -74.0060, "days": 5}'
```

#### Search Knowledge Base

```bash
curl -X POST "http://localhost:8000/knowledge/search" \
     -H "Content-Type: application/json" \
     -d '{"category": "crop_management", "crop": "tomato"}'
```

## 🗂️ Project Structure

```
FarmLLM/
├── main.py                 # FastAPI application
├── streamlit_app.py        # Streamlit web interface
├── rag_system.py          # RAG system implementation
├── knowledge_base.py      # Agricultural knowledge data
├── weather_service.py     # Weather API integration
├── config.py              # Configuration settings
├── setup.py               # Setup script
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── chroma_db/            # Vector database storage
```

## 🌱 Knowledge Base Categories

- **Crop Management**: Growing guides for various crops
- **Soil Management**: Soil health, testing, and improvement
- **Pest & Disease**: Integrated pest management strategies
- **Weather & Climate**: Weather-based farming advice
- **Livestock**: Animal care and management
- **Equipment**: Farm equipment maintenance and usage

## 🔧 Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `WEATHER_API_KEY`: OpenWeatherMap API key (optional)
- `CHROMA_PERSIST_DIRECTORY`: Vector database storage path
- `DEBUG`: Enable debug mode (True/False)
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)

### Model Configuration

- **Embedding Model**: `sentence-transformers/all-MiniLM-L6-v2`
- **LLM Model**: `gpt-3.5-turbo`
- **Chunk Size**: 1000 characters
- **Chunk Overlap**: 200 characters

## 🚀 Deployment

### Local Development

The setup script handles all dependencies and configuration for local development.

### Production Deployment

1. Set up a production environment
2. Configure environment variables
3. Use a production WSGI server like Gunicorn
4. Set up reverse proxy with Nginx
5. Configure SSL certificates

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation at http://localhost:8000/docs
- Review the knowledge base categories for available topics

## 🔮 Future Enhancements

- [ ] Mobile app interface
- [ ] Integration with IoT sensors
- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Integration with farm management software
- [ ] Real-time market price integration
- [ ] Disease detection from images
- [ ] Crop yield prediction models

---

**Built with ❤️ for farmers and agricultural communities**
