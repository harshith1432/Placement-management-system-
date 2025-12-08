# Placement Management System

A complete Flask-based web application for managing student placements with automatic WhatsApp and voice notifications.

## Features

### Admin Dashboard
- 🔐 Secure login with default credentials (admin/admin)
- 👥 Create and manage teacher accounts
- 📚 View all classes and students
- 📊 Placement statistics and overview
- ✏️ Full edit access to all data

### Teacher Dashboard
- 📋 Create and manage classes
- 👨‍🎓 Add, edit, and delete students
- 📱 Automatic placement notifications
- 📈 Class-wise placement tracking

### Student Management
Complete CRUD operations with fields:
- **Personal Info**: USN, Full Name, Email, Phone, Mother Tongue
- **Parent Info**: Name, Email, Phone
- **Placement Info**: Company Name, Package, Confirmation Letter

### Automatic Actions
When a student's placement is confirmed:
1. 📱 **WhatsApp Message**: Automated message sent to parent's WhatsApp
2. 🔊 **Voice Message**: Generated using Google Text-to-Speech (gTTS) in parent's language
3. ☎️ **Phone Call**: Voice call via Twilio with placement details
4. ✅ **Status Update**: Student marked as "Placed"

## Technology Stack

- **Backend**: Flask (Python) + SQLAlchemy ORM
- **Database**: SQLite3
- **Frontend**: HTML5 + CSS3 + JavaScript
- **Voice Messages**: Google Text-to-Speech (gTTS)
- **WhatsApp**: Node.js bot with whatsapp-web.js (Selenium + Chrome)
- **Phone Calls**: Twilio API with TwiML voice responses
- **Multi-language**: 11 Indian languages support
- **Theme**: Modern responsive design (Blue + White)

## Project Structure

```
Placement Management System/
│
├── app.py                      # Flask application with all routes
├── models.py                   # SQLAlchemy database models
├── translator.py               # 11-language translation engine
├── notification_generator.py   # Multi-channel notification templates
├── voice_generator.py          # Google TTS integration (gTTS)
├── whatsapp_automation.py      # Node.js bot automation (Selenium)
├── twilio_calling.py           # Twilio phone call integration
│
├── index.js                    # Node.js WhatsApp bot server
├── package.json                # NPM dependencies
├── requirements.txt            # Python dependencies
│
├── static/
│   ├── css/
│   │   └── style.css           # Modern responsive stylesheet
│   ├── js/
│   │   └── main.js             # Frontend JavaScript
│   ├── uploads/                # Student document uploads
│   └── audio/                  # Generated voice messages
│
├── templates/                  # 22 HTML Jinja2 templates
│   ├── base.html               # Base template
│   ├── login*.html             # Login pages (admin/teacher/choice)
│   ├── *_dashboard.html        # Dashboard pages
│   ├── add_*.html              # Add forms
│   ├── edit_*.html             # Edit forms
│   ├── view_*.html             # View pages
│   └── *.html                  # Error pages (404, 500)
│
├── instance/
│   └── placement.db            # SQLite database
│
├── logs/                       # Application logs
│   └── whatsapp_log_*.json     # Message logs
│
├── tokens/                     # WhatsApp session tokens
│   └── placement_bot/          # Automation session data
│
└── README.md                   # This documentation
```

## Installation & Setup

### 1. Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- WhatsApp Web access (for notifications)

### 2. Install Dependencies

```bash
cd "d:\projects softwares\Placement Management System"
pip install -r requirements.txt
```

### 3. Configure Twilio Phone Calls (Optional)

To enable phone call notifications, set these environment variables:

```bash
# Windows PowerShell
$env:TWILIO_ACCOUNT_SID = "your_account_sid"
$env:TWILIO_AUTH_TOKEN = "your_auth_token"
$env:TWILIO_PHONE_NUMBER = "+1234567890"
```

Or on Linux/Mac:
```bash
export TWILIO_ACCOUNT_SID="your_account_sid"
export TWILIO_AUTH_TOKEN="your_auth_token"
export TWILIO_PHONE_NUMBER="+1234567890"
```

Without these, phone calls won't be sent but WhatsApp and voice messages still work.

### 4. WhatsApp Setup (First Time Only)

Before using WhatsApp notifications, run the setup script once:

```bash
python setup_whatsapp.py
```

This will:
1. Open a browser window with WhatsApp Web
2. Display a QR code in the terminal
3. Prompt you to scan the QR with your phone
4. Save your session for automatic background use

**After setup**, the bot works silently:
- No browser windows open
- Messages sent in background
- Works without interruption
- Continues across app restarts

### 4. Run the Application

```bash
python app.py
```

The Flask application starts at `http://localhost:5000`
The WhatsApp Node.js bot auto-starts and runs on port 3000

## Default Login Credentials

```
Username: admin
Password: admin
```

## Usage Guide

### Admin Workflow

1. **Login** with admin credentials
2. **Create Teacher Accounts**
   - Go to "Add Teacher" button
   - Fill in username, password, and optional details
3. **View All Teachers/Classes/Students**
   - Use menu options to view and manage
4. **Edit/Delete** any teacher, class, or student

### Teacher Workflow

1. **Login** with your credentials (created by admin)
2. **Create Classes**
   - Go to "Add Class" button
   - Enter Course and Specialisation
3. **Add Students to Class**
   - Open Class Dashboard
   - Click "Add Student"
   - Fill required fields
4. **Update Placement Information**
   - Edit student details
   - Fill Company Name and Package
   - Automatic notifications will trigger
5. **View Class Statistics**
   - See placement status and student details

### Student Data Management

#### Adding a Student
1. Open a class
2. Click "Add Student"
3. Fill all required fields
4. (Optional) Upload company confirmation letter
5. (Optional) Fill company name and package to trigger notifications

#### Editing a Student
1. Open student details
2. Click "Edit"
3. Update any field
4. If company/package filled for first time, notifications trigger

#### Deleting a Student
1. Open student details or class dashboard
2. Click "Delete" button
3. Confirm deletion

## Automatic Notifications

### When Triggered
Notifications are sent when:
- Company Name field is filled
- Package field is filled
- Student hasn't received notification yet

### What Happens (3 Parallel Channels)

1. **WhatsApp Message**: 
   - Automated message via WhatsApp Web (Node.js bot)
   - Sent to parent's WhatsApp number
   - Language: Parent's mother tongue

2. **Voice Call**: 
   - Automated TTS voice message via Google Text-to-Speech
   - Saved as MP3 in `static/audio/`
   - Language: Parent's mother tongue

3. **Phone Call** (if Twilio configured):
   - Automated voice call via Twilio API
   - Plays TwiML voice response with placement details
   - Parent hears message directly on phone

### Multi-language Support

**11 Indian Languages Supported:**
- English (en)
- Hindi (hi)
- Tamil (ta)
- Telugu (te)
- Kannada (ka)
- Malayalam (ml)
- Marathi (mr)
- Gujarati (gu)
- Bengali (bn)
- Punjabi (pa)
- Urdu (ur)

Language determined by student's "Mother Tongue" field.

## Database Models

### User Model
- Username (unique)
- Password (hashed)
- Role (admin/teacher)
- Active status

### Teacher Model
- Associated User
- Full Name, Email, Phone
- Department
- Classes (relationship)

### Class Model
- Course, Specialisation
- Associated Teacher
- Students (relationship)

### Student Model
- USN (unique), Full Name, Email, Phone
- Parent Name, Email, Phone
- Mother Tongue
- Company Name, Package (optional)
- Confirmation Letter (file path)
- Notification sent status & timestamp

## Security Features

- ✅ Password hashing using Werkzeug security
- ✅ Session-based authentication
- ✅ Role-based access control
- ✅ SQL injection protection via SQLAlchemy ORM
- ✅ CSRF protection considerations
- ✅ File upload validation
- ✅ Secure file storage

## Configuration

### File Upload Settings
- **Max File Size**: 10 MB
- **Allowed Extensions**: PDF, DOC, DOCX, JPG, JPEG, PNG
- **Storage**: `static/uploads/`

### Database
- **Type**: SQLite
- **Location**: `database.db`
- **Auto-creation**: On first run

### Session
- **Secret Key**: Generated securely
- **Timeout**: Based on Flask defaults

## Troubleshooting

### WhatsApp Notifications Not Sending
1. Ensure WhatsApp Web bot is running (check port 3000)
2. Verify bot session is active (check `tokens/placement_bot/`)
3. Check phone number format (+91XXXXX XXXXX)
4. Review logs in `logs/whatsapp_log_*.json`

### Voice Messages Not Generated
1. Verify gTTS is installed: `pip install gtts`
2. Check `static/audio/` directory exists
3. Ensure internet connection (gTTS uses Google API)
4. Try with English language first

### Phone Calls Not Working
1. Verify Twilio environment variables are set
2. Check account balance in Twilio console
3. Verify phone numbers have correct format with country code
4. Check `twilio_calling.py` integration is enabled

### Database Issues
1. Delete `instance/placement.db` to reset
2. Restart application to recreate
3. Check permissions on instance directory
4. Verify SQLite3 is installed

### WhatsApp Bot Not Starting
1. Check Node.js is installed: `node --version`
2. Install NPM dependencies: `npm install` (in project root)
3. Check port 3000 is not in use
4. Review bot session in `tokens/placement_bot/`

## API Endpoints

### Authentication
- `GET /login` - Login page
- `POST /login` - Login (username, password)
- `GET /logout` - Logout

### Admin Routes
- `GET /admin/dashboard` - Admin dashboard
- `GET /admin/teachers/add` - Add teacher form
- `POST /admin/teachers/add` - Create teacher
- `GET /admin/teachers` - View all teachers
- `GET /admin/teacher/<id>` - Teacher details
- `GET /admin/teacher/<id>/edit` - Edit teacher form
- `POST /admin/teacher/<id>/edit` - Update teacher
- `POST /admin/teacher/<id>/delete` - Delete teacher

### Teacher Routes
- `GET /teacher/dashboard` - Teacher dashboard
- `GET /teacher/class/add` - Add class form
- `POST /teacher/class/add` - Create class

### Class Routes
- `GET /class/<id>/dashboard` - Class dashboard
- `GET /class/<id>/edit` - Edit class form
- `POST /class/<id>/edit` - Update class
- `POST /class/<id>/delete` - Delete class

### Student Routes
- `GET /class/<id>/student/add` - Add student form
- `POST /class/<id>/student/add` - Create student
- `GET /student/<id>` - Student details
- `GET /student/<id>/edit` - Edit student form
- `POST /student/<id>/edit` - Update student
- `POST /student/<id>/delete` - Delete student

## Customization

### Notification Messages
Edit in `notification_generator.py`:
- WhatsApp message templates
- Voice message scripts (multilingual)
- Phone call TwiML responses

### Twilio Voice Configuration
Edit in `twilio_calling.py`:
- Voice parameters (rate, pitch)
- Message content
- Call routing logic

### Languages & Translation
Edit in `translator.py`:
- Add new languages
- Modify existing translations
- Change default language

## Performance Considerations

- **Database**: SQLite suitable for small to medium deployments
- **File Uploads**: Implement cleanup for old files periodically
- **Voice Generation**: Async processing recommended for large batches
- **Scaling**: Upgrade to PostgreSQL for production

## Backup & Recovery

### Database Backup
```bash
# Copy database.db to backup location
cp database.db database.db.backup
```

### File Uploads Backup
```bash
# Backup uploads directory
cp -r static/uploads uploads.backup
```

## Development & Deployment

### Development Mode
```bash
# Already running with debug=True
python app.py
```

## Production Deployment

### Environment Variables
```bash
# Flask
FLASK_ENV=production
FLASK_DEBUG=0

# Twilio (optional, for phone calls)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890
```

### Recommended Setup
1. Use PostgreSQL instead of SQLite
2. Deploy with Gunicorn/uWSGI server
3. Use Nginx as reverse proxy
4. Configure HTTPS/SSL certificates
5. Run WhatsApp bot as separate service
6. Use supervisor/systemd for process management
7. Set up log rotation for large deployments

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review application logs
3. Verify all dependencies are installed
4. Check database integrity

## Credits

Built with Flask, SQLAlchemy, and modern web technologies.

---

**Version**: 1.0  
**Last Updated**: December 2024  
**Python Version**: 3.8+
