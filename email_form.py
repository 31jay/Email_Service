import streamlit as st

def render_email_form():
    """Render the email composition form"""
    st.subheader("Compose Email")
    
    # Subject input
    subject = st.text_input(
        "Subject",
        placeholder="Enter email subject",
        help="Email subject line"
    )
    
    # Message input
    message = st.text_area(
        "Message",
        height=200,
        placeholder="Enter your message here...\n\nUse {field_name} for personalization (e.g., Dear {name})",
        help="Use curly braces {} with field names for personalization"
    )
    
    # Message preview
    if message:
        st.markdown("**Message Preview:**")
        preview = message.replace("{", "**{").replace("}", "}**")
        st.markdown(f"*{preview}*")
    
    # Attachments
    st.subheader("Attachments")
    attachments = st.file_uploader(
        "Select files to attach",
        accept_multiple_files=True,
        help="Upload files to attach to emails"
    )
    
    if attachments:
        st.write("**Selected files:**")
        for file in attachments:
            st.write(f"- {file.name} ({file.size} bytes)")
    
    return subject, message, attachments