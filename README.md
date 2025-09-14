# Email Sender App

A clean, professional Streamlit application for sending personalized emails to selected recipients from Google Sheets data.

## Features

### 📧 Email Management
- Compose personalized emails with dynamic field replacement
- Support for attachments (multiple files)
- Real-time message preview
- Bulk email sending with progress tracking

### 📊 Data Integration
- Direct Google Sheets integration
- Advanced filtering and search capabilities
- Interactive recipient selection with checkboxes
- Bulk selection options (All/None/Filtered)

### 🔐 Flexible Configuration
- **Manual Mode**: Direct input of sheet links and SMTP settings
- **KSC Mode**: Secure configuration loading from secrets file
- Password-protected access for sensitive configurations

### 🎨 Modern Interface
- Elegant dark theme
- Clean, minimal design
- Responsive layout
- Professional styling without excessive emojis

## Installation

### Prerequisites
- Python 3.8 or higher
- Google Sheets with public access or "Anyone with link can view" permission

### Setup Steps

1. **Clone or download the project files:**
   ```bash
   git clone <repository-url>
   cd email-sender-app
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure secrets (for KSC mode):**
   ```bash
   mkdir .streamlit
   cp secrets.toml.template .streamlit/secrets.toml
   ```

4. **Edit the secrets file:**
   ```toml
   # .streamlit/secrets.toml
   ksc_password = "your_secure_password"
   sheet_link = "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit"
   field_name = "name"
   smtp_server = "smtp.gmail.com"
   smtp_port = 587
   smtp_email = "your-email@gmail.com"
   smtp_password = "your-app-password"
   ```

## Usage

### Starting the Application
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

### Configuration Modes

#### Manual Mode
1. Select "Manual" in the sidebar
2. Enter your Google Sheet URL
3. Specify the field name for personalization (e.g., "name")
4. Configure SMTP settings (server, port, email, password)

#### KSC Mode
1. Select "KSC" in the sidebar
2. Enter the KSC password
3. Configuration loads automatically from `secrets.toml`

### Sending Emails

1. **Compose Email:**
   - Enter subject line
   - Write your message using `{field_name}` for personalization
   - Example: "Dear {name}, welcome to our service!"
   - Add attachments if needed

2. **Select Recipients:**
   - Use search and filters to find specific recipients
   - Select individuals with checkboxes
   - Use bulk selection buttons for convenience

3. **Send:**
   - Click "Send Emails"
   - Monitor progress with the progress bar
   - Review success/error reports

## File Structure

```
email-sender-app/
├── app.py                    # Main application entry point
├── requirements.txt          # Python dependencies
├── README.md                # This file
├── .streamlit/
│   └── secrets.toml         # KSC configuration (create manually)
├── components/
│   ├── sidebar.py           # Sidebar configuration UI
│   ├── email_form.py        # Email composition interface
│   └── data_table.py        # Data display and selection
└── utils/
    ├── data_loader.py       # Google Sheets data loading
    └── email_sender.py      # Email sending functionality
```

## Google Sheets Setup

### Sheet Requirements
- First row should contain column headers
- Include an email column (any column with "email" in the name)
- Make sure the sheet is publicly accessible or shared properly

### URL Formats Supported
- Full Google Sheets URLs: `https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit`
- Direct CSV export URLs
- Any publicly accessible CSV URL

### Example Sheet Structure
| name    | email              | company   | status |
|---------|-------------------|-----------|---------|
| John    | john@example.com  | Tech Corp | Active  |
| Jane    | jane@example.com  | StartupXY | Pending |

## Email Personalization

### Field Replacement
Use curly braces `{}` with column names from your sheet:
- `{name}` - Replaced with the name column value
- `{email}` - Replaced with the email column value
- `{company}` - Replaced with the company column value

### Example Message
```
Dear {name},

We're excited to welcome you to our platform! 

Your account for {company} has been set up successfully.

Best regards,
The Team
```

## SMTP Configuration

### Gmail Setup
1. Enable 2-Factor Authentication
2. Generate an App Password:
   - Go to Google Account settings
   - Security → App passwords
   - Generate password for "Mail"
   - Use this password in SMTP configuration

### Common SMTP Settings
| Provider | Server          | Port | Security |
|----------|----------------|------|----------|
| Gmail    | smtp.gmail.com | 587  | TLS      |
| Outlook  | smtp.live.com  | 587  | TLS      |
| Yahoo    | smtp.mail.yahoo.com | 587 | TLS   |

## Security Notes

### KSC Mode Security
- Store sensitive credentials in `secrets.toml`
- Never commit secrets file to version control
- Use strong passwords for KSC access
- Regularly rotate SMTP passwords

### Best Practices
- Use app-specific passwords instead of main account passwords
- Regularly audit sent emails and recipients
- Test with small batches before bulk sending
- Keep your dependencies updated

## Troubleshooting

### Common Issues

**"Failed to load data"**
- Verify Google Sheet is publicly accessible
- Check the sheet URL format
- Ensure the sheet contains data

**"SMTP Authentication failed"**
- Verify email and password are correct
- For Gmail, use App Password instead of regular password
- Check SMTP server and port settings

**"No email found for recipient"**
- Ensure your sheet has a column containing "email" in the name
- Check for empty email fields in selected rows

**"Permission denied" for attachments**
- Verify file is not corrupted or locked
- Check file size limits (most email providers limit to 25MB)

### Error Reporting
The app provides detailed error messages in expandable sections. Check these for specific information about failed email sends.

## License

This project is provided as-is for educational and professional use. Please ensure compliance with email sending regulations and your organization's policies.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review error messages in the app's expandable error sections
3. Verify your Google Sheets and SMTP configurations

---

**Note**: Always test with a small number of recipients before sending bulk emails to ensure everything works correctly.