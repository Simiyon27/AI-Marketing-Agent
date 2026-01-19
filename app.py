import os
import streamlit as st
from dotenv import load_dotenv
from utils import MarketingAgent

# Load environment variables
load_dotenv()

# Page Configuration
st.set_page_config(page_title="AI Marketing Agent", page_icon="🚀", layout="wide")

# Custom CSS for styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar for Inputs
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/1995/1995515.png", width=50)
    st.title("Project Details")
    st.markdown("Enter your project info so the agent can analyze it.")
    
    project_name = st.text_input("Project Name", "My Awesome SaaS")
    description = st.text_area("What does it do?", "An AI tool that helps people...")
    audience = st.text_input("Target Audience", "Freelancers, Agencies...")
    usp = st.text_input("Unique Selling Point (USP)", "Cheaper and faster than...")
    
    generate_btn = st.button("🚀 Deploy Marketing Agent")

# Main Content Area
st.title("🤖 MarketMaster: Your AI CMO")
st.markdown("---")

if generate_btn:
    # Now that we imported 'os', this line will work!
    if not os.getenv("OPENAI_API_KEY"):
        st.error("❌ API Key not found. Please set your .env file.")
        st.info("💡 Hint: Create a file named .env and add: OPENAI_API_KEY=sk-...")
    else:
        # Initialize the Agent
        agent = MarketingAgent(project_name, description, audience, usp)
        
        with st.spinner("Analyzing market data and generating strategy..."):
            # Create Tabs for organized output
            tab1, tab2, tab3 = st.tabs(["📊 Strategic Analysis", "✍️ Copy & Assets", "🗓️ Content Calendar"])
            
            with tab1:
                st.subheader("Strategic Market Analysis")
                strategy = agent.analyze_strategy()
                st.markdown(strategy)
                
            with tab2:
                st.subheader("High-Conversion Copywriting")
                copy = agent.generate_copy()
                st.markdown(copy)
                
            with tab3:
                st.subheader("5-Day Launch Plan")
                calendar = agent.create_calendar()
                st.markdown(calendar)
                
            st.success("Analysis Complete!")

else:
    st.info("👈 Please fill in the details on the left sidebar to generate your marketing plan.")
    st.markdown("""
    ### What this Agent can do:
    - **Critique** your current business idea.
    - **Write** high-converting landing page headlines.
    - **Plan** your social media content calendar.
    """)