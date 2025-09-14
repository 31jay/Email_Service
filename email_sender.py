import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import streamlit as st
import re

def personalize_message(message, row_data, field_name):
    """Personalize message with data from the row"""
    personalized = message
    
    # Find all placeholders in the message (e.g., {name}, {Selected Team})
    placeholders = re.findall(r'{([^}]+)}', message)
    
    for placeholder in placeholders:
        if placeholder in row_data:
            value = str(row_data[placeholder])
            personalized = personalized.replace(f'{{{placeholder}}}', value)
        elif placeholder == field_name and field_name in row_data:
            value = str(row_data[field_name])
            personalized = personalized.replace(f'{{{placeholder}}}', value)
    
    return personalized

def send_single_email(smtp_server, sender_email, sender_password, recipient_email, 
                     subject, message, attachments=None):
    """Send a single email"""
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        
        # Add message body
        msg.attach(MIMEText(message, 'plain'))
        
        # Add attachments
        if attachments:
            for attachment in attachments:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename= {attachment.name}'
                )
                msg.attach(part)
                # Reset file pointer for next email
                attachment.seek(0)
        
        # Send email
        with smtplib.SMTP(smtp_server['server'], smtp_server['port']) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
        
        return True, None
        
    except Exception as e:
        return False, str(e)

def send_emails(selected_rows, subject, message, smtp_config, field_name, attachments=None):
    """Send emails to selected recipients"""
    success_count = 0
    error_count = 0
    errors = []
    
    # Progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    total_emails = len(selected_rows)
    
    for idx, (_, row) in enumerate(selected_rows.iterrows()):
        # Update progress
        progress = (idx + 1) / total_emails
        progress_bar.progress(progress)
        status_text.text(f"Sending email {idx + 1} of {total_emails}")
        
        # Get recipient email
        recipient_email = None
        for col in row.index:
            if 'email' in col.lower():
                recipient_email = row[col]
                break
        
        if not recipient_email:
            error_count += 1
            errors.append(f"No email found for row {idx + 1}")
            continue
        
        # Personalize message
        personalized_message = personalize_message(message, row, field_name)
        
        # Personalize subject
        personalized_subject = personalize_message(subject, row, field_name)
        
        # Send email to individual recipient
        success, error = send_single_email(
            smtp_config,
            smtp_config['SMTP_USERNAME'],
            smtp_config['SMTP_PASSWORD'],
            recipient_email,
            personalized_subject,
            personalized_message,
            attachments
        )
        
        if success:
            success_count += 1
        else:
            error_count += 1
            errors.append(f"Failed to send to {recipient_email}: {error}")
    
    # Clear progress bar
    progress_bar.empty()
    status_text.empty()
    
    # Show detailed errors if any
    if errors:
        with st.expander("View Errors"):
            for error in errors:
                st.error(error)
    
    return success_count, error_count