
import streamlit as st

# Page settings
st.set_page_config(
    page_title="AI-Powered Synthetic User Platform",
    page_icon="🤖",
    layout="wide"
)

# Project heading
st.title("🤖 AI-Powered Synthetic User Generation Platform")

st.write(
    "A platform that creates virtual users to understand "
    "customer behaviour and test product ideas."
)

st.divider()

# Sidebar navigation
st.sidebar.title("Project Navigation")

module = st.sidebar.selectbox(
    "Select a Module",
    [
        "Home",
        "Module 1 - Persona Generation",
        "Module 2 - Psychological Profiling",
        "Module 3 - Memory Management",
        "Module 4 - Interview and Survey",
        "Module 5 - Product Testing",
        "Module 6 - User Journey Simulation",
        "Module 7 - Analytics and Insights",
        "Module 8 - Multi-Agent Interaction",
        "Module 9 - Data Analysis",
        "Module 10 - Experiment Management and Reporting"
    ]
)

# Home page
if module == "Home":
    st.header("Welcome to the Synthetic User Platform")

    st.write(
        "This project simulates different types of customers "
        "to study their preferences, behaviour and product feedback."
    )

    st.subheader("Project Workflow")

    st.write("1. Generate synthetic users")
    st.write("2. Understand their psychological profiles")
    st.write("3. Store user memories")
    st.write("4. Conduct interviews and surveys")
    st.write("5. Test product features")
    st.write("6. Simulate customer journeys")
    st.write("7. Analyse feedback and insights")
    st.write("8. Enable multi-agent interactions")
    st.write("9. Analyse product data")
    st.write("10. Manage experiments and generate reports")

# Module pages - starter placeholders
else:
    st.header(module)

    st.info(
        "This module is part of the project. "
        "Its Python logic will be developed and connected step by step."
    )

    st.write(
        "The goal is to build an integrated synthetic user "
        "research platform."
    )

