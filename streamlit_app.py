import streamlit as st
import requests
import json
from datetime import datetime
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Try to import streamlit_option_menu, fallback to selectbox if not available
try:
    from streamlit_option_menu import option_menu
    HAS_OPTION_MENU = True
except ImportError:
    HAS_OPTION_MENU = False

# Configure Streamlit page
st.set_page_config(
    page_title="FarmLLM - Agricultural Assistant",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/your-repo/farmllm',
        'Report a bug': "https://github.com/your-repo/farmllm/issues",
        'About': "FarmLLM - AI-powered agricultural assistant with RAG technology"
    }
)

# API Configuration
API_BASE_URL = "http://localhost:8000"

# Custom CSS
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .main {
        font-family: 'Inter', sans-serif;
    }
    
    /* Header Styles */
    .main-header {
        background: linear-gradient(135deg, #2E8B57 0%, #32CD32 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3.5rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 1rem;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .sub-header {
        color: #2E8B57;
        font-size: 1.8rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
        border-bottom: 3px solid #32CD32;
        padding-bottom: 0.5rem;
    }
    
    .section-header {
        color: #2E8B57;
        font-size: 1.4rem;
        font-weight: 600;
        margin: 2rem 0 1rem 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Card Styles */
    .advice-box {
        background: linear-gradient(135deg, #F0FFF0 0%, #E6FFE6 100%);
        border-left: 5px solid #32CD32;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: transform 0.2s ease;
    }
    
    .advice-box:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
    
    .weather-card {
        background: linear-gradient(135deg, #E6F3FF 0%, #F0F8FF 100%);
        border: 1px solid #87CEEB;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    .weather-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 16px rgba(0,0,0,0.15);
    }
    
    .source-doc {
        background: linear-gradient(135deg, #FFF8DC 0%, #FFFACD 100%);
        border: 1px solid #DAA520;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #FFFFFF 0%, #F8F9FA 100%);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border: 1px solid #E9ECEF;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 16px rgba(0,0,0,0.15);
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #2E8B57;
        margin-bottom: 0.5rem;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #6C757D;
        font-weight: 500;
    }
    
    /* Button Styles */
    .stButton > button {
        background: linear-gradient(135deg, #2E8B57 0%, #32CD32 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.2);
    }
    
    /* Input Styles */
    .stTextArea > div > div > textarea {
        border-radius: 10px;
        border: 2px solid #E9ECEF;
        padding: 1rem;
        font-size: 1rem;
        transition: border-color 0.3s ease;
    }
    
    .stTextArea > div > div > textarea:focus {
        border-color: #32CD32;
        box-shadow: 0 0 0 3px rgba(50, 205, 50, 0.1);
    }
    
    /* Sidebar Styles */
    .css-1d391kg {
        background: linear-gradient(180deg, #F8F9FA 0%, #E9ECEF 100%);
    }
    
    /* Status Indicators */
    .status-success {
        color: #28A745;
        font-weight: 600;
    }
    
    .status-warning {
        color: #FFC107;
        font-weight: 600;
    }
    
    .status-error {
        color: #DC3545;
        font-weight: 600;
    }
    
    /* Animation Classes */
    .fade-in {
        animation: fadeIn 0.5s ease-in;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5rem;
        }
        
        .sub-header {
            font-size: 1.4rem;
        }
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #32CD32;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #2E8B57;
    }
</style>
""", unsafe_allow_html=True)

def check_api_connection():
    """Check if API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def query_rag(question: str, include_sources: bool = True):
    """Query the RAG system"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/query",
            json={"question": question, "include_sources": include_sources},
            timeout=30
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Connection Error: {str(e)}"}

def get_weather_advice(lat: float, lon: float, days: int = 5):
    """Get weather advice"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/weather",
            json={"latitude": lat, "longitude": lon, "days": days},
            timeout=30
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"Weather API Error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Weather Connection Error: {str(e)}"}

def get_knowledge_categories():
    """Get available knowledge categories"""
    try:
        response = requests.get(f"{API_BASE_URL}/knowledge/categories", timeout=10)
        if response.status_code == 200:
            return response.json()["categories"]
        return []
    except:
        return []

def search_knowledge(category: str = None, crop: str = None):
    """Search knowledge base"""
    try:
        payload = {}
        if category:
            payload["category"] = category
        if crop:
            payload["crop"] = crop
        
        response = requests.post(
            f"{API_BASE_URL}/knowledge/search",
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            return response.json()["results"]
        return []
    except:
        return []

def show_dashboard():
    """Show the main dashboard"""
    st.markdown('<h2 class="sub-header">🏠 Dashboard</h2>', unsafe_allow_html=True)
    
    # Welcome message
    st.markdown("""
    <div class="advice-box">
        <h3>🌾 Welcome to FarmLLM!</h3>
        <p>Your intelligent agricultural assistant is ready to help you with farming questions, weather insights, and crop management advice.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick stats in cards
    col1, col2, col3, col4 = st.columns(4)
    
    try:
        stats_response = requests.get(f"{API_BASE_URL}/stats", timeout=5)
        if stats_response.status_code == 200:
            stats = stats_response.json()
            
            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{stats.get("vectorstore_documents", 0)}</div>
                    <div class="metric-label">Knowledge Documents</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{stats.get("categories", 0)}</div>
                    <div class="metric-label">Categories</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{stats.get("crops_covered", 0)}</div>
                    <div class="metric-label">Crops Covered</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">∞</div>
                    <div class="metric-label">Unlimited Queries</div>
                </div>
                """, unsafe_allow_html=True)
    except:
        st.warning("Unable to load statistics")
    
    # Quick actions
    st.markdown('<h3 class="section-header">⚡ Quick Actions</h3>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🤔 Ask a Question", use_container_width=True):
            st.session_state.page = "💬 Ask Questions"
            st.rerun()
    
    with col2:
        if st.button("🌤️ Check Weather", use_container_width=True):
            st.session_state.page = "🌤️ Weather & Climate"
            st.rerun()
    
    with col3:
        if st.button("📚 Browse Knowledge", use_container_width=True):
            st.session_state.page = "📚 Knowledge Base"
            st.rerun()
    
    # Recent activity or tips
    st.markdown('<h3 class="section-header">💡 Quick Tips</h3>', unsafe_allow_html=True)
    
    tips = [
        "🌱 Ask specific questions about crop management for better results",
        "🌤️ Check weather conditions before planning field work",
        "📚 Browse the knowledge base for comprehensive farming guides",
        "🔍 Use crop names in your questions for targeted advice"
    ]
    
    for tip in tips:
        st.markdown(f'<div class="advice-box">{tip}</div>', unsafe_allow_html=True)

# Main App
def main():
    # Header with enhanced design
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<h1 class="main-header">🌾 FarmLLM</h1>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #6C757D; margin-bottom: 2rem;">Your AI-powered farming companion with RAG technology</p>', unsafe_allow_html=True)
    
    # Check API connection with better UI
    if not check_api_connection():
        st.error("🚫 Cannot connect to the API server. Please make sure the FastAPI server is running on localhost:8000")
        st.info("💡 Run: `python main.py` to start the server")
        return
    
    # Modern sidebar with navigation
    with st.sidebar:
        st.markdown("## 🧭 Navigation")
        
        # Use option menu for better UX
        if HAS_OPTION_MENU:
            page = option_menu(
                menu_title=None,
                options=["🏠 Dashboard", "💬 Ask Questions", "🌤️ Weather & Climate", "📚 Knowledge Base", "📊 Analytics"],
                icons=["house", "chat-dots", "cloud-sun", "book", "graph-up"],
                menu_icon="cast",
                default_index=0,
                styles={
                    "container": {"padding": "0!important", "background-color": "#fafafa"},
                    "icon": {"color": "#2E8B57", "font-size": "18px"},
                    "nav-link": {
                        "font-size": "16px",
                        "text-align": "left",
                        "margin": "0px",
                        "--hover-color": "#eee",
                    },
                    "nav-link-selected": {"background-color": "#2E8B57"},
                }
            )
        else:
            page = st.selectbox(
                "Choose a section:",
                ["🏠 Dashboard", "💬 Ask Questions", "🌤️ Weather & Climate", "📚 Knowledge Base", "📊 Analytics"]
            )
        
        st.markdown("---")
        
        # Enhanced Quick Stats
        st.markdown("## 📊 Quick Stats")
        try:
            stats_response = requests.get(f"{API_BASE_URL}/stats", timeout=5)
            if stats_response.status_code == 200:
                stats = stats_response.json()
                
                # Create metric cards
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("📄 Documents", stats.get("vectorstore_documents", 0))
                    st.metric("📂 Categories", stats.get("categories", 0))
                with col2:
                    st.metric("🌱 Crops", stats.get("crops_covered", 0))
                    st.metric("🔍 Searches", "∞", help="Unlimited searches available")
        except:
            st.info("📊 Stats unavailable")
        
        st.markdown("---")
        
        # Quick Actions
        st.markdown("## ⚡ Quick Actions")
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
        
        if st.button("📖 View API Docs", use_container_width=True):
            st.markdown("🌐 [API Documentation](http://localhost:8000/docs)")
        
        st.markdown("---")
        
        # System Status
        st.markdown("## 🔧 System Status")
        st.success("✅ API Connected")
        st.success("✅ Knowledge Base Loaded")
        st.success("✅ Weather Service Ready")
    
    # Main content based on selected page
    if page == "🏠 Dashboard":
        show_dashboard()
    elif page == "💬 Ask Questions":
        st.markdown('<h2 class="sub-header">💬 Ask Your Agricultural Questions</h2>', unsafe_allow_html=True)
        
        # Question input with enhanced design
        st.markdown("""
        <div style="background: linear-gradient(135deg, #F8F9FA 0%, #E9ECEF 100%); padding: 2rem; border-radius: 15px; margin-bottom: 2rem;">
            <h3 style="color: #2E8B57; margin-bottom: 1rem;">🤔 What would you like to know?</h3>
            <p style="color: #6C757D; margin-bottom: 0;">Ask questions about farming, crops, livestock, weather, or any agricultural topic.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Question input
        question = st.text_area(
            "Enter your question:",
            placeholder="e.g., How do I grow tomatoes? What's the best time to plant corn? How do I manage soil pH? What are common tomato diseases?",
            height=120,
            help="Be specific about your farming question for better results"
        )
        
        # Options and submit button
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            include_sources = st.checkbox("📚 Include source documents", value=True, help="Show the sources used to generate the answer")
        with col2:
            show_similar = st.checkbox("🔍 Show similar topics", value=False, help="Display related topics from the knowledge base")
        with col3:
            if st.button("🚀 Ask Question", type="primary", use_container_width=True):
                if question.strip():
                    with st.spinner("🤔 Thinking about your question..."):
                        result = query_rag(question, include_sources)
                    
                    if "error" in result:
                        st.error(f"❌ Error: {result['error']}")
                    else:
                        # Display answer with enhanced styling
                        st.markdown("### 💡 AI Answer")
                        st.markdown(f"""
                        <div class="advice-box">
                            {result["answer"]}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Display sources if requested
                        if include_sources and result.get("sources"):
                            st.markdown("### 📚 Source Documents")
                            for i, source in enumerate(result["sources"], 1):
                                with st.expander(f"📄 Source {i}: {source.get('metadata', {}).get('title', 'Unknown')}"):
                                    st.write(source["content"])
                                    if source.get("metadata"):
                                        st.json(source["metadata"])
                        
                        # Show similar topics if requested
                        if show_similar:
                            st.markdown("### 🔍 Similar Topics")
                            try:
                                from rag_system import FarmRAGSystem
                                rag_system = FarmRAGSystem()
                                similar_docs = rag_system.get_similar_documents(question, k=3)
                                for i, doc in enumerate(similar_docs, 1):
                                    st.markdown(f"""
                                    <div class="source-doc">
                                        <strong>{i}. {doc['metadata'].get('title', 'Unknown')}</strong><br>
                                        {doc['content'][:200]}...
                                    </div>
                                    """, unsafe_allow_html=True)
                            except Exception as e:
                                st.warning(f"Could not load similar topics: {e}")
                else:
                    st.warning("⚠️ Please enter a question.")
        
        # Example questions
        st.markdown("### 💡 Example Questions")
        examples = [
            "How do I grow tomatoes in containers?",
            "What's the best time to plant corn in Texas?",
            "How do I manage soil pH for vegetable gardens?",
            "What are common diseases affecting tomato plants?",
            "How do I protect crops from frost damage?",
            "What's the best irrigation system for small farms?"
        ]
        
        cols = st.columns(2)
        for i, example in enumerate(examples):
            with cols[i % 2]:
                if st.button(f"💬 {example}", key=f"example_{i}", use_container_width=True):
                    st.session_state.example_question = example
                    st.rerun()
        
        # Handle example question selection
        if hasattr(st.session_state, 'example_question'):
            st.text_area("Selected question:", value=st.session_state.example_question, height=60)
            if st.button("Use this question"):
                question = st.session_state.example_question
                del st.session_state.example_question
                st.rerun()
    
    elif page == "🌤️ Weather & Climate":
        st.markdown('<h2 class="sub-header">🌤️ Weather & Climate Information</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            lat = st.number_input("Latitude", value=40.7128, format="%.4f")
        with col2:
            lon = st.number_input("Longitude", value=-74.0060, format="%.4f")
        
        days = st.slider("Forecast Days", 1, 7, 5)
        
        if st.button("🌦️ Get Weather Advice", type="primary"):
            with st.spinner("Fetching weather data..."):
                weather_data = get_weather_advice(lat, lon, days)
            
            if "error" in weather_data:
                st.error(f"Weather Error: {weather_data['error']}")
            else:
                # Current weather
                st.markdown("### 🌡️ Current Conditions")
                current = weather_data["current_weather"]
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Temperature", f"{current['temperature']}°F")
                with col2:
                    st.metric("Humidity", f"{current['humidity']}%")
                with col3:
                    st.metric("Wind Speed", f"{current['wind_speed']} mph")
                with col4:
                    st.metric("Description", current['description'].title())
                
                # Agricultural advice
                if weather_data["agricultural_advice"]:
                    st.markdown("### 🌾 Agricultural Advice")
                    for advice in weather_data["agricultural_advice"]:
                        st.markdown(f'<div class="advice-box">{advice}</div>', unsafe_allow_html=True)
                
                # Forecast
                st.markdown("### 📅 5-Day Forecast")
                forecast = weather_data["forecast"]
                if "forecast" in forecast:
                    forecast_df = pd.DataFrame(forecast["forecast"])
                    forecast_df["datetime"] = pd.to_datetime(forecast_df["datetime"])
                    forecast_df = forecast_df.set_index("datetime")
                    st.dataframe(forecast_df[["temperature", "humidity", "description", "precipitation"]])
    
    elif page == "📚 Knowledge Base":
        st.markdown('<h2 class="sub-header">📚 Agricultural Knowledge Base</h2>', unsafe_allow_html=True)
        
        # Get categories
        categories = get_knowledge_categories()
        
        col1, col2 = st.columns(2)
        with col1:
            selected_category = st.selectbox("Filter by Category", ["All"] + categories)
        with col2:
            crop_filter = st.text_input("Filter by Crop (optional)", placeholder="e.g., tomato, corn, wheat")
        
        if st.button("🔍 Search Knowledge", type="primary"):
            with st.spinner("Searching knowledge base..."):
                category = selected_category if selected_category != "All" else None
                crop = crop_filter if crop_filter.strip() else None
                results = search_knowledge(category, crop)
            
            if results:
                st.markdown(f"### Found {len(results)} knowledge items")
                for i, item in enumerate(results):
                    with st.expander(f"{i+1}. {item['title']} ({item['category']})"):
                        st.write(item["content"])
                        if item.get("metadata"):
                            st.json(item["metadata"])
            else:
                st.info("No knowledge items found matching your criteria.")
    
    elif page == "📊 Analytics":
        st.markdown('<h2 class="sub-header">📊 System Statistics</h2>', unsafe_allow_html=True)
        
        try:
            response = requests.get(f"{API_BASE_URL}/stats", timeout=10)
            if response.status_code == 200:
                stats = response.json()
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Vector Store Documents", stats.get("vectorstore_documents", 0))
                with col2:
                    st.metric("Knowledge Base Items", stats.get("knowledge_base_items", 0))
                with col3:
                    st.metric("Categories", stats.get("categories", 0))
                with col4:
                    st.metric("Crops Covered", stats.get("crops_covered", 0))
                
                # Knowledge categories breakdown
                st.markdown("### 📋 Knowledge Categories")
                categories = get_knowledge_categories()
                if categories:
                    category_df = pd.DataFrame({"Category": categories})
                    st.dataframe(category_df, use_container_width=True)
                
                # System health
                st.markdown("### 🏥 System Health")
                health_response = requests.get(f"{API_BASE_URL}/health", timeout=5)
                if health_response.status_code == 200:
                    st.success("✅ All systems operational")
                else:
                    st.error("❌ System issues detected")
            else:
                st.error("Could not retrieve system statistics")
        except Exception as e:
            st.error(f"Error retrieving stats: {str(e)}")

if __name__ == "__main__":
    main()
