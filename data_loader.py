import pandas as pd
import streamlit as st
import re

def extract_sheet_id(url):
    """Extract Google Sheet ID from URL"""
    pattern = r'/spreadsheets/d/([a-zA-Z0-9-_]+)'
    match = re.search(pattern, url)
    return match.group(1) if match else None

def load_data(sheet_link, config_type):
    """Load data from Google Sheets"""
    try:
        if config_type == "KSC":
            # For KSC mode, sheet_link is already configured
            sheet_url = sheet_link
        else:
            # For manual mode, process the provided link
            if not sheet_link:
                st.error("Please provide a Google Sheet link")
                return None
            
            sheet_url = sheet_link
        
        # Convert Google Sheets URL to CSV export URL
        if 'docs.google.com/spreadsheets' in sheet_url:
            sheet_id = extract_sheet_id(sheet_url)
            if sheet_id:
                csv_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv"
            else:
                st.error("Invalid Google Sheets URL")
                return None
        else:
            csv_url = sheet_url
        
        # Load the data
        with st.spinner("Loading data from sheet..."):
            df = pd.read_csv(csv_url)
            
            # Clean column names (remove extra spaces)
            df.columns = df.columns.str.strip()
            
            # Display basic info about loaded data
            st.success(f"Loaded {len(df)} records with {len(df.columns)} columns")
            
            # Show column names
            with st.expander("View Columns"):
                st.write("Available columns:", list(df.columns))
            
            return df
            
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        st.info("Make sure the Google Sheet is publicly accessible or shared with 'Anyone with the link can view'")
        return None