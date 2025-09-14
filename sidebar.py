import streamlit as st
import toml
import os

def load_ksc_config():
    """Load KSC configuration from secrets.toml"""
    try:
        secrets = st.secrets
        return {
            'sheet_link': secrets.get('sheet_link', ''),
            'field_name': secrets.get('field_name', ''),
            'smtp': {
                'server': secrets.get('SMTP_SERVER', ''),
                'port': secrets.get('SMTP_PORT', 587),
                'SMTP_USERNAME': secrets.get('SMTP_USERNAME', ''),
                'SMTP_PASSWORD': secrets.get('SMTP_PASSWORD', ''),
                'SENDER_NAME': secrets.get('SENDER_NAME', ''),
                'SENDER_EMAIL': secrets.get('SENDER_EMAIL', '')
            }
        }
    except Exception as e:
        st.error(f"Error loading KSC config: {str(e)}")
        return None

def render_sidebar():
    """Render the sidebar configuration"""
    st.sidebar.header("Configuration")
    
    # Configuration type selection
    config_type = st.sidebar.selectbox(
        "Configuration Mode",
        ["Manual", "KSC"],
        help="Choose Manual for custom input or KSC to load from secrets"
    )
    
    sheet_link = None
    field_name = None
    smtp_config = None
    
    if config_type == "Manual":
        # Manual configuration
        st.sidebar.subheader("Data Source")
        sheet_link = st.sidebar.text_input(
            "Google Sheet Link",
            placeholder="Enter Google Sheets URL"
        )
        
        field_name = st.sidebar.text_input(
            "Field Name for Replacement",
            placeholder="e.g., name, email",
            help="Field in sheet to use for message personalization"
        )
        
        st.sidebar.subheader("SMTP Configuration")
        smtp_server = st.sidebar.text_input("SMTP Server", placeholder="smtp.gmail.com")
        smtp_port = st.sidebar.number_input("SMTP Port", value=587, min_value=1, max_value=65535)
        smtp_email = st.sidebar.text_input("Email", placeholder="your-email@gmail.com")
        smtp_password = st.sidebar.text_input("Password", type="password")
        
        if smtp_server and smtp_email and smtp_password:
            smtp_config = {
                'server': smtp_server,
                'port': int(smtp_port),
                'email': smtp_email,
                'password': smtp_password
            }
    
    elif config_type == "KSC":
        # KSC configuration
        st.sidebar.subheader("KSC Authentication")
        ksc_password = st.sidebar.text_input("KSC Password", type="password")
        
        if ksc_password:
            # Verify password against secrets
            try:
                expected_password = st.secrets.get('ksc_password', '')
                if ksc_password == expected_password:
                    config = load_ksc_config()
                    if config:
                        sheet_link = config['sheet_link']
                        field_name = config['field_name']
                        smtp_config = config['smtp']
                        st.sidebar.success("KSC configuration loaded")
                    else:
                        st.sidebar.error("Failed to load KSC configuration")
                else:
                    st.sidebar.error("Invalid KSC password")
            except Exception as e:
                st.sidebar.error("KSC configuration not available")
    
    # Display current configuration status
    if sheet_link or smtp_config:
        st.sidebar.subheader("Status")
        if sheet_link:
            st.sidebar.success("Data source configured")
        if smtp_config:
            st.sidebar.success("SMTP configured")
    
    return config_type, sheet_link, field_name, smtp_config