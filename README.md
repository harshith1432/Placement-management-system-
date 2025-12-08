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
2. 🔊 **Voice Message**: Local TTS generates message in parent's language
3. ✅ **Status Update**: Student marked as "Placed"

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5 + CSS3 + JavaScript
- **TTS**: pyttsx3 (local, no API keys)
- **WhatsApp**: Selenium with Headless Chrome (background automation)
- **Theme**: Light institutional (White + Blue)

## Project Structure

```
Placement Management System/
│
├── app.py                      # Main Flask application
├── models.py                   # Database models
├── voice_generator.py          # TTS functionality
├── whatsapp_automation.py      # WhatsApp automation
├── requirements.txt            # Python dependencies
├── database.db                 # SQLite database
│
├── static/
│   ├── css/
│   │   └── style.css          # Main stylesheet
│   ├── js/                    # JavaScript files
│   ├── uploads/               # Student documents
│   └── audio/                 # Generated voice messages
│
└── templates/
    ├── base.html              # Base template
    ├── login.html             # Login page
    ├── admin_dashboard.html   # Admin dashboard
    ├── teacher_dashboard.html # Teacher dashboard
    ├── class_dashboard.html   # Class view
    ├── add_student.html       # Add student form
    ├── edit_student.html      # Edit student form
    ├── view_student.html      # Student details
    ├── add_teacher.html       # Add teacher form
    ├── view_teachers.html     # Teachers list
    ├── view_teacher.html      # Teacher details
    ├── edit_teacher.html      # Edit teacher
    ├── add_class.html         # Add class form
    ├── edit_class.html        # Edit class
    ├── admin_view_classes.html # All classes
    ├── admin_view_students.html # All students
    ├── 404.html               # 404 error page
    └── 500.html               # 500 error page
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

### 3. WhatsApp Setup (First Time Only)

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

The application will start at `http://localhost:5000`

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

### What Happens
1. **Text Message**: Congratulations message sent via WhatsApp Web
2. **Voice Note**: Generated using pyttsx3 in student's language
3. **Status Update**: Student marked as "Placed"

### WhatsApp Setup

For WhatsApp automation to work:

1. **Open WhatsApp Web**
   - Visit https://web.whatsapp.com in your browser
   - Scan QR code with your phone
   - Keep the tab open during notification sending

2. **Phone Number Format**
   - Use format: +91XXXXX XXXXX (with country code)
   - Application will auto-format if needed

3. **Message Log**
   - All message attempts are logged in `logs/` directory
   - Check logs for debugging

## Voice Message Customization

The voice messages are generated using **pyttsx3** with support for multiple languages:

- English (en)
- Hindi (hi)
- Tamil (ta)
- Telugu (te)
- Kannada (ka)
- Malayalam (ml)
- Marathi (mr)

The student's "Mother Tongue" field determines the voice language.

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
1. Ensure WhatsApp Web tab is open
2. Check browser console for errors
3. Verify phone number format (+91XXXXX XXXXX)
4. Check logs in `logs/` directory

### Voice Messages Not Generated
1. Verify pyttsx3 is installed: `pip install pyttsx3`
2. Check `static/audio/` directory exists
3. Ensure sufficient disk space
4. Try with English language first

### Database Issues
1. Delete `database.db` to reset
2. Restart application to recreate
3. Check permissions on database directory

### Import Errors
1. Ensure all packages installed: `pip install -r requirements.txt`
2. Use correct Python version: Python 3.8+
3. Create virtual environment if needed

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

### Changing Theme Colors
Edit `static/css/style.css`:
```css
:root {
    --primary: #1e40af;           /* Change blue color */
    --primary-light: #3b82f6;
    --primary-dark: #1e3a8a;
    /* ... other colors ... */
}
```

### Modifying WhatsApp Message
Edit `whatsapp_automation.py` in `send_placement_notification()` method

### Changing Voice Message
Edit `voice_generator.py` in `generate_placement_message()` method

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

### Production Deployment
1. Set `debug=False` in app.py
2. Use production WSGI server (Gunicorn, uWSGI)
3. Set up environment variables
4. Use PostgreSQL instead of SQLite
5. Configure HTTPS/SSL
6. Use reverse proxy (Nginx)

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
