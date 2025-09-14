import streamlit as st
import pandas as pd
from sidebar import render_sidebar
from email_form import render_email_form
from data_table import render_data_table
from email_sender import send_emails
from data_loader import load_data
import toml

# Page config
st.set_page_config(
    page_title="Email Sender",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark theme
st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
    }
    .stSelectbox > div > div {
        background-color: #262730;
        color: white;
    }
    .stTextInput > div > div {
        background-color: #262730;
        color: white;
    }
    .stTextArea > div > div {
        background-color: #262730;
        color: white;
    }
    .stButton > button {
        background-color: #FF4B4B;
        color: white;
        border: none;
        border-radius: 5px;
    }
    .stDataFrame {
        background-color: #262730;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #FAFAFA;
    }
    .stMarkdown {
        color: #FAFAFA;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.title("Email Sender")
    
    # Initialize session state
    if 'df' not in st.session_state:
        st.session_state.df = None
    if 'smtp_config' not in st.session_state:
        st.session_state.smtp_config = None
    if 'field_name' not in st.session_state:
        st.session_state.field_name = None
    
    # Sidebar configuration
    config_type, sheet_link, field_name, smtp_config = render_sidebar()
    
    # Load data if configuration is provided
    if config_type and ((config_type == "Manual" and sheet_link and field_name) or config_type == "KSC"):
        try:
            df = load_data(sheet_link, config_type)
            if df is not None:
                st.session_state.df = df
                st.session_state.field_name = field_name
                st.session_state.smtp_config = smtp_config
                
                # Main content area
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    subject, message, attachments = render_email_form()
                
                with col2:
                    if st.session_state.df is not None:
                        selected_rows = render_data_table(st.session_state.df)
                        
                        # Send emails section
                        if st.button("Send Emails", type="primary", width='stretch'):
                            if not selected_rows.empty and subject and message and st.session_state.smtp_config:
                                with st.spinner("Sending emails..."):
                                    success_count, error_count = send_emails(
                                        selected_rows,
                                        subject,
                                        message,
                                        st.session_state.smtp_config,
                                        st.session_state.field_name,
                                        attachments
                                    )
                                
                                if success_count > 0:
                                    st.success(f"Successfully sent {success_count} emails")
                                if error_count > 0:
                                    st.error(f"Failed to send {error_count} emails")
                            else:
                                st.warning("Please select recipients, add subject/message, and configure SMTP settings")
            else:
                st.error("Failed to load data")
        except Exception as e:
            st.error(f"Error: {str(e)}")
    else:
        st.info("Please configure the settings in the sidebar to get started")

if __name__ == "__main__":
    main()