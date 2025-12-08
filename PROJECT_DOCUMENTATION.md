# 📚 PLACEMENT MANAGEMENT SYSTEM - COMPLETE DOCUMENTATION

## Table of Contents
1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [Features & Capabilities](#features--capabilities)
4. [Technology Stack](#technology-stack)
5. [Project Structure](#project-structure)
6. [Database Schema](#database-schema)
7. [Installation & Setup](#installation--setup)
8. [How It Works - Detailed Flow](#how-it-works---detailed-flow)
9. [Core Modules Explained](#core-modules-explained)
10. [API Endpoints](#api-endpoints)
11. [User Workflows](#user-workflows)
12. [Notification System](#notification-system)
13. [Troubleshooting](#troubleshooting)
14. [Future Enhancements](#future-enhancements)

---

## Project Overview

The **Placement Management System** is a comprehensive Flask-based web application designed to automate and streamline the college placement process. It provides a complete solution for managing student placements with **automatic multilingual notifications** via WhatsApp, voice messages, and phone calls.

### Key Objectives
✅ Centralized placement data management  
✅ Automated parent notifications in 11 languages  
✅ Real-time placement tracking  
✅ Easy-to-use web interface  
✅ Multi-user support (Admin & Teachers)  

### Who Uses It?
- **Admins**: Create teacher accounts, view all placements, generate reports
- **Teachers**: Manage students, classes, and mark placements
- **Parents**: Receive instant notifications via WhatsApp and voice

---

## System Architecture

```
┌─────────────────────────────────────────────────────────┐
│          PLACEMENT MANAGEMENT SYSTEM                     │
│                                                          │
│  ┌───────────────────────────────────────────────┐      │
│  │   FRONTEND (Web Browser)                      │      │
│  │   - Admin Dashboard                           │      │
│  │   - Teacher Dashboard                         │      │
│  │   - Student Management Forms                  │      │
│  └────────────────┬────────────────────────────┘      │
│                   │                                    │
│                   ▼                                    │
│  ┌───────────────────────────────────────────────┐      │
│  │   FLASK WEB SERVER (Backend)                  │      │
│  │   - User Authentication & Session             │      │
│  │   - Route Handlers                            │      │
│  │   - Business Logic                            │      │
│  └────────────────┬────────────────────────────┘      │
│                   │                                    │
│      ┌────────────┼────────────┐                      │
│      ▼            ▼            ▼                      │
│  ┌────────┐  ┌─────────┐  ┌────────────┐           │
│  │SQLite  │  │Node.js  │  │Python      │           │
│  │Database│  │WhatsApp │  │Modules     │           │
│  │        │  │Bot      │  │(Voice,etc) │           │
│  └────────┘  └─────────┘  └────────────┘           │
│      ▼            ▼            ▼                      │
│      └────────────┼────────────┘                      │
│                   ▼                                    │
│  ┌───────────────────────────────────────────────┐      │
│  │   NOTIFICATION SYSTEM                         │      │
│  │   - WhatsApp Messages                         │      │
│  │   - Voice Messages (gTTS)                     │      │
│  │   - Phone Calls (Twilio - Optional)           │      │
│  └───────────────────────────────────────────────┘      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## Features & Capabilities

### 1. Admin Dashboard
**Purpose**: Full system control and oversight

**Capabilities**:
- 🔐 Secure login with admin credentials
- 👥 Create/manage teacher accounts
- 📚 View all classes and students
- 📊 Placement statistics and analytics
- ✏️ Edit/delete any student or teacher
- 📱 View notification history
- 🔄 Reset system data if needed

**Access**: `http://localhost:5000/admin/login`  
**Default Credentials**: `admin` / `admin`

### 2. Teacher Dashboard
**Purpose**: Class and student management

**Capabilities**:
- 📋 Create and manage classes
- 👨‍🎓 Add new students with full details
- ✏️ Edit student information
- 🗑️ Remove students from class
- 📱 Send placement notifications
- 📈 Track class-wise placements
- 🔐 Secure logout

**Access**: `http://localhost:5000/teacher/login`

### 3. Student Management
**Purpose**: Complete student lifecycle management

**Student Information Stored**:
- **Academic**: USN, Class, Course
- **Personal**: Full Name, Email, Phone
- **Linguistic**: Mother Tongue (for notifications)
- **Family**: Parent Name, Parent Phone, Parent Email
- **Placement**: Company, Package, Confirmation Letter

**Supported Mother Tongues** (11 Languages):
1. English (en)
2. Hindi (hi)
3. Kannada (kn)
4. Tamil (ta)
5. Telugu (te)
6. Malayalam (ml)
7. Gujarati (gu)
8. Marathi (mr)
9. Punjabi (pa)
10. Bengali (bn)
11. Odia (or)

### 4. Automatic Placement Notifications
**Trigger**: When a student is marked as "Placed"

**Notification Types**:

#### 📱 WhatsApp Text Message
- Conversational, friendly tone
- Includes: Student name, Company name, Package
- Automatically translated to parent's mother tongue
- Sent via WhatsApp Web automation

**Example (Kannada)**:
```
ನಮಸ್ಕಾರ! ನಿಮ್ಮ ಮಗುವಾದ Harshith D ಅವರು Google ಕಂಪನಿಯಲ್ಲಿ 
ಕೆಲಸಕ್ಕೆ ಆಯ್ಕೆಯಾಗಿದ್ದಾರೆ. ಸಂಪ್ರದಾಯ: ₹25 ಲಕ್ಷ ರೂಪಾಯಿ
```

#### 🎵 Voice Message (Audio)
- Generated using Google Text-to-Speech (gTTS)
- Slightly formal tone suitable for reading
- Saved as MP3 file
- Can be downloaded from system
- All 11 languages supported

#### 📞 Phone Call (Optional with Twilio)
- Natural conversational greeting
- Simple, direct congratulations message
- Requires Twilio account setup
- Automatically calls parent's phone number
- Uses recorded voice via TwiML

---

## Technology Stack

### Backend
- **Framework**: Flask (Python 3.8+)
- **ORM**: SQLAlchemy
- **Database**: SQLite3
- **Session Management**: Flask-Session

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Responsive design
- **JavaScript**: Form validation, interactivity
- **Design**: Light theme (White + Blue)

### WhatsApp Automation
- **Library**: Selenium with whatsapp-web.js
- **Browser**: Headless Chromium
- **Method**: WhatsApp Web API via Browser
- **Mode**: Headless (no visible window)

### Voice & Translation
- **Text-to-Speech**: Google TTS (gTTS v2.4.0)
- **Translation**: googletrans (online) + Pre-built (offline)
- **Languages**: 11 Indian languages + English
- **Audio Format**: MP3

### Phone Calling (Optional)
- **Service**: Twilio
- **API**: Twilio REST API
- **Format**: TwiML (Twilio Markup Language)
- **Features**: Auto-dialing, voice scripts

---

## Project Structure

```
Placement Management System/
│
├── CORE APPLICATION FILES
│   ├── app.py                      # Main Flask application (1185 lines)
│   ├── models.py                   # Database models (SQLAlchemy)
│   ├── requirements.txt            # Python dependencies
│   └── database.db                 # SQLite database
│
├── NOTIFICATION SYSTEM
│   ├── notification_generator.py   # Generate all 3 notification types
│   ├── translator.py               # Multilingual translation engine
│   ├── voice_generator.py          # Audio generation with gTTS
│   ├── twilio_calling.py           # Twilio integration for calls
│   └── whatsapp_automation.py      # WhatsApp bot integration
│
├── FRONTEND ASSETS
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css           # Main stylesheet
│   │   ├── js/
│   │   │   └── main.js             # JavaScript utilities
│   │   ├── audio/                  # Generated voice message files
│   │   └── uploads/                # Student documents
│   │
│   └── templates/                  # Jinja2 HTML templates
│       ├── base.html               # Base template with navbar
│       ├── login.html              # User login page
│       ├── admin_dashboard.html    # Admin overview
│       ├── teacher_dashboard.html  # Teacher overview
│       ├── class_dashboard.html    # Class details & students
│       ├── add_student.html        # Student creation form
│       ├── edit_student.html       # Student edit form
│       ├── view_student.html       # Student details view
│       ├── add_teacher.html        # Teacher creation form (admin only)
│       ├── view_teachers.html      # Teachers list (admin only)
│       ├── view_teacher.html       # Teacher details (admin only)
│       ├── edit_teacher.html       # Teacher edit form (admin only)
│       ├── add_class.html          # Class creation form
│       ├── edit_class.html         # Class edit form
│       ├── admin_view_classes.html # All classes (admin only)
│       ├── admin_view_students.html # All students (admin only)
│       ├── 404.html                # Not found page
│       └── 500.html                # Server error page
│
├── NODE.JS BOT (WhatsApp Automation)
│   ├── index.js                    # Node.js bot server
│   ├── package.json                # npm dependencies
│   ├── package-lock.json           # Locked dependency versions
│   │
│   ├── .wwebjs_auth/               # WhatsApp session storage
│   └── .wwebjs_cache/              # Browser cache
│
├── DATA STORAGE
│   ├── tokens/                     # Puppeteer tokens for browser
│   ├── whatsapp_session/           # WhatsApp session info
│   ├── instance/
│   │   └── secret_key.txt          # Flask secret key
│   ├── logs/                       # Application logs
│   └── static/audio/               # Generated audio files
│
├── DOCUMENTATION
│   ├── README.md                   # Quick start guide
│   ├── NOTIFICATION_SYSTEM_COMPLETE.md  # Notification documentation
│   ├── TWILIO_SETUP_GUIDE.md       # Phone calling setup
│   └── PROJECT_DOCUMENTATION.md    # THIS FILE
│
└── CONFIGURATION
    └── __pycache__/               # Python compiled files
```

---

## Database Schema

### Users Table
Stores admin and teacher login credentials
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'teacher',  -- 'admin' or 'teacher'
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);
```

### Teachers Table
Stores teacher profile information
```sql
CREATE TABLE teachers (
    id INTEGER PRIMARY KEY,
    user_id INTEGER UNIQUE NOT NULL,
    full_name VARCHAR(120),
    email VARCHAR(120),
    phone VARCHAR(15),
    department VARCHAR(100),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
);
```

### Classes Table
Stores class/batch information
```sql
CREATE TABLE classes (
    id INTEGER PRIMARY KEY,
    teacher_id INTEGER NOT NULL,
    course VARCHAR(100) NOT NULL,      -- e.g., "B.Tech"
    specialisation VARCHAR(100),       -- e.g., "Computer Science"
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY(teacher_id) REFERENCES teachers(id)
);
```

### Students Table
Core table with all student information
```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    class_id INTEGER NOT NULL,
    usn VARCHAR(20) UNIQUE NOT NULL,
    full_name VARCHAR(120) NOT NULL,
    email_id VARCHAR(120),
    phone_number VARCHAR(15),
    mother_tongue VARCHAR(50),
    parent_name VARCHAR(120),
    parent_email VARCHAR(120),
    parent_phone VARCHAR(15),
    company_name VARCHAR(120),
    package VARCHAR(50),               -- e.g., "25 LPA"
    confirmation_letter_path VARCHAR(255),
    is_placed BOOLEAN DEFAULT FALSE,
    notification_sent BOOLEAN DEFAULT FALSE,
    notification_sent_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(class_id) REFERENCES classes(id)
);
```

### User Sessions Table
Tracks active user sessions
```sql
CREATE TABLE user_sessions (
    id INTEGER PRIMARY KEY,
    session_id VARCHAR(255) UNIQUE,
    user_id INTEGER,
    created_at DATETIME,
    expires_at DATETIME
);
```

---

## Installation & Setup

### Prerequisites
- ✅ Windows/Linux/Mac OS
- ✅ Python 3.8 or higher
- ✅ Node.js 14 or higher
- ✅ pip (Python package manager)
- ✅ npm (Node package manager)
- ✅ Chrome/Chromium browser (for WhatsApp)

### Step 1: Install Python Dependencies

```bash
cd "d:\projects softwares\Placement Management System"
pip install -r requirements.txt
```

**Main Dependencies**:
```
Flask==2.3.0
Flask-SQLAlchemy==3.0.0
Flask-Session==0.4.0
gTTS==2.4.0
googletrans==4.0.0rc1
twilio==9.0.0
Werkzeug==2.3.0
selenium==4.0.0
```

### Step 2: Install Node.js Dependencies

```bash
npm install
```

**Main npm Packages**:
- `whatsapp-web.js`: WhatsApp Web automation
- `puppeteer`: Headless browser automation
- `express`: API server
- `axios`: HTTP client

### Step 3: Run the Application

```bash
python app.py
```

**Expected Output**:
```
    ╔═══════════════════════════════════════════════════════════╗
    ║     PLACEMENT MANAGEMENT SYSTEM - Flask Application      ║
    ╚═══════════════════════════════════════════════════════════╝

    🔐 Default Admin Credentials:
       Username: admin
       Password: admin

    🌐 Starting server at http://localhost:5000

    📋 Features:
       ✓ Admin Dashboard with full control
       ✓ Teacher Dashboard with class management
       ✓ Student CRUD operations
       ✓ Automatic placement notifications
       ✓ WhatsApp + Voice message automation

    🤖 WhatsApp Bot Status:
       Starting Node.js bot (Venom-Bot)...
```

### Step 4: First-Time WhatsApp Setup

On first run, you'll see a **QR code** in the console:
```
[BOT] 📱 Please scan this QR code with your WhatsApp mobile app
[QR CODE APPEARS HERE]
```

1. Open WhatsApp on your phone
2. Go to Settings → Linked Devices
3. Tap "Link a Device"
4. Scan the QR code shown in the terminal
5. Approve access on your phone
6. Wait for "✅ WhatsApp client is ready!"

### Step 5: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

---

## How It Works - Detailed Flow

### Complete Placement Notification Flow

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: TEACHER ADDS STUDENT & MARKS AS PLACED              │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: VERIFY STUDENT DATA                                 │
│ - Check parent phone number exists                           │
│ - Validate mother tongue is supported                        │
│ - Confirm company & package information                      │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: GENERATE MULTILINGUAL CONTENT                       │
│                                                               │
│ ┌─────────────────────────────────────────────────────┐    │
│ │ TRANSLATION ENGINE (translator.py)                 │    │
│ │ Input: English message + mother_tongue             │    │
│ │ Process: Translate to student's native language    │    │
│ │ Output: Translated text with placeholders replaced │    │
│ └─────────────────────────────────────────────────────┘    │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: CREATE THREE NOTIFICATION TYPES                     │
│                                                               │
│ A) WHATSAPP MESSAGE                                          │
│    - Friendly, conversational tone                           │
│    - Uses translated text                                    │
│    - Includes emojis for engagement                          │
│    - Format: "{greeting} {student_name} {company} ..."     │
│                                                               │
│ B) VOICE SCRIPT                                              │
│    - Slightly formal for TTS reading                         │
│    - Complete placement details                              │
│    - Suitable for audio generation                           │
│    - Format: More formal congratulations message             │
│                                                               │
│ C) CALL SCRIPT (Optional)                                    │
│    - Natural conversational greeting                         │
│    - Simple and direct                                       │
│    - For phone calls via Twilio                              │
│    - Format: Simple greeting + facts + congratulations      │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 5: SEND WHATSAPP MESSAGE                               │
│                                                               │
│ Process:                                                     │
│ 1. Formatted message sent to Node.js bot API                │
│ 2. Bot processes via WhatsApp Web                            │
│ 3. Message delivered to parent's WhatsApp                    │
│ 4. Confirmation logged in database                           │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 6: GENERATE VOICE MESSAGE                              │
│                                                               │
│ Process:                                                     │
│ 1. Voice script passed to gTTS (Google TTS)                 │
│ 2. gTTS converts text to natural speech                      │
│ 3. Audio generated in parent's language                      │
│ 4. MP3 file saved locally with unique name                   │
│ 5. File available for download from dashboard               │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 7: OPTIONAL - MAKE PHONE CALL                          │
│ (Only if Twilio credentials configured)                      │
│                                                               │
│ Process:                                                     │
│ 1. Check Twilio environment variables                        │
│ 2. Initialize Twilio client                                  │
│ 3. Format call script with placeholders                      │
│ 4. Create TwiML response with voice message                  │
│ 5. Initiate call to parent's phone number                    │
│ 6. Parent hears voice message automatically                  │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 8: UPDATE DATABASE                                     │
│ - Mark student as "is_placed = TRUE"                        │
│ - Set "notification_sent = TRUE"                            │
│ - Record "notification_sent_at = CURRENT_TIME"              │
│ - Log notification details                                   │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ ✅ PLACEMENT NOTIFICATION COMPLETE                           │
│                                                               │
│ Parent receives:                                             │
│ - WhatsApp text message (immediate)                          │
│ - Voice message file (optional - can be sent manually)       │
│ - Phone call (if Twilio enabled)                             │
│ - All in their native language!                              │
└─────────────────────────────────────────────────────────────┘
```

---

## Core Modules Explained

### 1. app.py - Main Flask Application

**Size**: 1,185 lines  
**Purpose**: Central application hub

**Key Components**:

#### Bot Management (NodeBotManager Class)
- Starts Node.js WhatsApp bot on application startup
- Manages bot process lifecycle
- Handles QR code generation
- Provides graceful shutdown

```python
# Usage in app.py
bot_manager = NodeBotManager()
bot_manager.start_bot(debug_mode=False)
```

#### Authentication System
- Login page distinguishes admin vs teacher
- Session-based authentication
- Password hashing with werkzeug
- Role-based access control

#### Route Handlers
**Admin Routes**:
- `/admin/login` - Admin authentication
- `/admin/dashboard` - Admin overview
- `/admin/teachers` - Manage teachers
- `/admin/view-students` - All students
- `/admin/view-classes` - All classes

**Teacher Routes**:
- `/teacher/login` - Teacher authentication
- `/teacher/dashboard` - Teacher overview
- `/class/<id>/dashboard` - Class details
- `/class/<id>/student/add` - Add student
- `/student/<id>/edit` - Edit student
- `/student/<id>` - View student details
- `/send-whatsapp-notification` - Send notifications

**Database Routes**:
- `/reset-db` - Reset database (admin only)

### 2. models.py - Database Models

**Size**: 173 lines  
**Purpose**: Define data structure

**Models**:

```python
User(id, username, password_hash, role, created_at, is_active)
  └─ Relationships: teacher (1:1)

Teacher(id, user_id, full_name, email, phone, department)
  └─ Relationships: classes (1:many), user (many:1)

Class(id, teacher_id, course, specialisation, is_active)
  └─ Relationships: students (1:many), teacher (many:1)

Student(id, class_id, usn, full_name, email, phone, mother_tongue,
        parent_name, parent_email, parent_phone, company_name, package,
        is_placed, notification_sent, notification_sent_at)
  └─ Relationships: class_ref (many:1)
```

### 3. translator.py - Multilingual Translation

**Size**: 228 lines  
**Purpose**: Convert messages to 11 languages

**Key Functions**:

#### get_language_code(mother_tongue)
Converts various mother_tongue formats to standard language codes
```python
get_language_code("Kannada")      # → "kn"
get_language_code("Hindi")        # → "hi"
get_language_code("kn")           # → "kn"
get_language_code("ಕನ್ನಡ")      # → "kn"
```

#### translate_message(message, target_language)
Translates message using online translation or pre-built fallback
```python
translate_message(
    "Congratulations! Your child...",
    "kn"
)
# Returns: "ಅಭಿನಂದನೆಗಳು! ನಿಮ್ಮ ಮಗುವಾದ..."
```

**Translation Sources** (Priority Order):
1. Pre-built translations (offline, fast)
2. googletrans (online, if available)
3. English fallback (if all else fails)

**Supported Languages**:
- Hindi, Kannada, Tamil, Telugu, Malayalam
- Gujarati, Marathi, Punjabi, Bengali, Odia, English

### 4. notification_generator.py - Notification Creation

**Size**: 262 lines  
**Purpose**: Generate all 3 notification types

**Main Function**:

```python
def generate_placement_notifications(student_name, company_name, package, mother_tongue):
    """
    Generate WhatsApp, voice, and call notifications
    
    Returns: {
        'whatsapp_message': str,     # Text for WhatsApp
        'voice_note_script': str,    # Script for TTS
        'call_script': str,          # Script for phone call
        'call_enabled': bool,        # True if Twilio configured
        'language': str,             # Full language name
        'language_code': str         # ISO 639-1 code
    }
    """
```

**CALL_SCRIPTS Dictionary**:
Pre-defined natural call scripts for all 11 languages:

```python
CALL_SCRIPTS = {
    'en': 'Hello. Your child {name} has been selected for a job at {company} with a package of {package} Lakh Rupees. Congratulations.',
    'kn': 'ನಮಸ್ಕಾರ. ನಿಮ್ಮ ಮಗುವಾದ {name} ಅವರು {company} ಕಂಪನಿಯಲ್ಲಿ {package} ಲಕ್ಷ ರೂಪಾಯಿ ಪ್ಯಾಕೇಜ್ ಜೊತೆ ಕೆಲಸಕ್ಕೆ ಆಯ್ಕೆಯಾಗಿದ್ದಾರೆ. ಅಭಿನಂದನೆಗಳು.',
    # ... 9 more languages
}
```

### 5. voice_generator.py - Audio Generation

**Size**: 264 lines  
**Purpose**: Convert text to speech

**Key Function**:

```python
def create_placement_notification_voice(message, mother_tongue, student_id):
    """
    Generate MP3 voice message using gTTS
    
    Returns: {
        'success': bool,
        'file_path': str,
        'filename': str,
        'file_size': int,
        'language': str,
        'original_text': str,
        'translated_text': str
    }
    """
```

**Process**:
1. Detect language from mother_tongue
2. Translate message to target language
3. Initialize gTTS (Google Text-to-Speech)
4. Generate MP3 with automatic speech synthesis
5. Save file to static/audio/ with unique name
6. Return file metadata

**Output Format**: MP3 (16kbps quality)

### 6. whatsapp_automation.py - WhatsApp Integration

**Size**: 560 lines  
**Purpose**: Send messages via WhatsApp Web

**Key Functions**:

#### initialize_whatsapp()
Starts Node.js bot and waits for initialization
```python
success = initialize_whatsapp()
# Displays QR code for login
```

#### send_placement_whatsapp(phone_number, message)
Sends placement notification via WhatsApp
```python
result = send_placement_whatsapp(
    "7760219195",
    "ನಮಸ್ಕಾರ! ನಿಮ್ಮ ಮಗುವಾದ Harshith D ಅವರು Google ಕಂಪನಿಯಲ್ಲಿ..."
)
```

**WhatsApp API Endpoint**: `http://localhost:3000/send`

### 7. twilio_calling.py - Phone Calling

**Size**: 250+ lines  
**Purpose**: Automated phone calls with Twilio

**Requires**:
```bash
export TWILIO_ACCOUNT_SID="your_account_sid"
export TWILIO_AUTH_TOKEN="your_auth_token"
export TWILIO_PHONE_NUMBER="+918088915514"
```

**Key Function**:

```python
def make_call_with_script(parent_phone, call_script, student_name, company_name):
    """
    Make phone call with voice message
    
    Returns: {
        'success': bool,
        'call_sid': str,
        'message': str,
        'error': str or None,
        'status': str
    }
    """
```

---

## API Endpoints

### WhatsApp Bot API (Node.js - Port 3000)

**POST /send**
Send text message via WhatsApp
```json
{
    "phone": "7760219195",
    "message": "ನಮಸ್ಕಾರ! ನಿಮ್ಮ ಮಗುವಾದ Harshith D..."
}
```

**POST /send-audio**
Send voice message via WhatsApp
```json
{
    "phone": "7760219195",
    "audioPath": "/path/to/audio.mp3"
}
```

**GET /status**
Check bot connection status
```json
{
    "status": "ready",
    "authenticated": true
}
```

**GET /health**
Health check endpoint
```json
{
    "status": "ok"
}
```

---

## User Workflows

### Workflow 1: Teacher Adding & Marking Student as Placed

```
START
  ↓
Teacher logs in → Accesses class dashboard
  ↓
Clicks "Add Student" button
  ↓
Fills student form:
  - USN, Name, Email, Phone
  - Mother Tongue (selects from dropdown)
  - Parent Name, Parent Phone, Parent Email
  - (Company, Package left empty for now)
  ↓
Submits form → Student added to database
  ↓
Teacher clicks on student record
  ↓
Clicks "Mark as Placed" button
  ↓
Fills placement details:
  - Company Name
  - Package (e.g., "25 LPA")
  - Upload confirmation letter (optional)
  ↓
Confirms placement → NOTIFICATION TRIGGERED
  ↓
System generates:
  1. WhatsApp message (in parent's language)
  2. Voice message (MP3 file)
  3. Phone call (if Twilio enabled)
  ↓
Parent receives notifications
  ↓
Teacher sees "Notification Sent ✓" status
  ↓
END
```

### Workflow 2: Admin Managing Teachers

```
START
  ↓
Admin logs in with credentials
  ↓
Goes to "Teacher Management"
  ↓
Can:
  - Add new teacher (create user account)
  - View teacher details
  - Edit teacher information
  - Delete teacher account
  ↓
Each teacher gets:
  - Unique username
  - Login credentials
  - Can create classes
  - Can manage students in their classes
  ↓
END
```

### Workflow 3: Parent Receiving Notifications

```
START
  ↓
Student gets placed
  ↓
Teacher marks as placed in system
  ↓
INSTANT: WhatsApp message arrives
  - "ನಮಸ್ಕಾರ! ನಿಮ್ಮ ಮಗುವಾದ Harshith D ಅವರು..."
  - In parent's native language
  ↓
OPTIONAL: Phone call
  - If Twilio enabled
  - Natural voice in parent's language
  - Automatic message playback
  ↓
OPTIONAL: Voice message
  - Can be downloaded from student record
  - MP3 format
  - Sent separately via WhatsApp if desired
  ↓
Parent confirms placement to child
  ↓
END
```

---

## Notification System

### Three-Layer Notification Architecture

#### Layer 1: WhatsApp Text Message
- **Speed**: Instant
- **Format**: Conversational text
- **Example**:
  ```
  ನಮಸ್ಕಾರ! ನಿಮ್ಮ ಮಗುವಾದ Harshith D ಅವರು Google ಕಂಪನಿಯಲ್ಲಿ 
  ಕೆಲಸಕ್ಕೆ ಆಯ್ಕೆಯಾಗಿದ್ದಾರೆ. ಸಂಪ್ರದಾಯ: ₹25 ಲಕ್ಷ ರೂಪಾಯಿ
  ```

#### Layer 2: Voice Message (MP3)
- **Speed**: Generated in ~5 seconds
- **Format**: Formal TTS audio
- **Delivery**: Can be shared manually or via WhatsApp
- **Quality**: Clear, professional voice
- **Example**:
  ```
  Audio file: placement_msg_5_60118_kn.mp3
  Size: ~120KB
  Language: Kannada (ಕನ್ನಡ)
  Duration: 15-20 seconds
  ```

#### Layer 3: Phone Call (Optional)
- **Speed**: Immediate (when Twilio configured)
- **Format**: Recorded voice via TwiML
- **Delivery**: Automatic to parent's phone
- **Fallback**: Gracefully disabled if no Twilio
- **Example**:
  ```
  IVR Flow:
  1. Ring parent's phone
  2. Play greeting in their language
  3. Auto-hangup after message
  4. Confirmation logged
  ```

### Placeholder Replacement

All messages use **three key placeholders**:
- `{name}` → Student's full name
- `{company}` → Company name
- `{package}` → Salary package (e.g., "25")

**Replacement Method** (regex-based):
```python
# Extract placeholders
placeholders = re.findall(r'\{(\w+)\}', message)
# Validate we have data
# Replace using .format()
final_message = template.format(
    name=student_name,
    company=company_name,
    package=package
)
```

### Language Detection Algorithm

```python
def get_language_code(mother_tongue):
    """
    Recognizes multiple input formats:
    - Full name: "Kannada", "Hindi", "Tamil"
    - ISO code: "kn", "hi", "ta"
    - Native script: "ಕನ್ನಡ", "हिंदी", "தமிழ்"
    
    Returns normalized ISO 639-1 code
    """
    # Normalize input
    tongue = mother_tongue.strip().lower()
    
    # Check pre-built mapping
    if tongue in LANGUAGE_MAP:
        return LANGUAGE_MAP[tongue]['code']
    
    # Fallback to English
    return 'en'
```

---

## Troubleshooting

### Issue 1: WhatsApp QR Code Not Appearing

**Symptoms**: No QR code visible when starting app

**Solutions**:
1. Check Node.js is installed: `node --version`
2. Verify npm packages: `npm list | grep whatsapp-web`
3. Clear browser cache: Delete `.wwebjs_cache/` folder
4. Try headless mode: Ensure browser not blocking

```bash
# Reinstall npm packages
npm install
```

### Issue 2: Translations Not Working

**Symptoms**: Messages appear in English only

**Causes**:
1. googletrans not installed
2. Internet connection down
3. Language code not recognized

**Solution**:
```bash
# Install translator
pip install googletrans==4.0.0rc1

# Check language support
python -c "from translator import LANGUAGE_MAP; print(LANGUAGE_MAP.keys())"
```

### Issue 3: Voice Messages Not Generating

**Symptoms**: gTTS error or no MP3 created

**Causes**:
1. gTTS not installed
2. No internet connection
3. Text encoding issues with non-Latin scripts

**Solution**:
```bash
# Reinstall gTTS
pip install gTTS==2.4.0

# Test voice generation
python -c "from gtts import gTTS; g = gTTS('Test'); g.save('test.mp3')"
```

### Issue 4: "TWILIO_ACCOUNT_SID not set"

**Symptoms**: Phone calls don't work

**Causes**:
- Twilio credentials not set as environment variables
- Not required for WhatsApp/voice (optional feature)

**Solution**:
```bash
# Windows PowerShell
$env:TWILIO_ACCOUNT_SID = "ACxxxxx"
$env:TWILIO_AUTH_TOKEN = "auth_token_here"
$env:TWILIO_PHONE_NUMBER = "+918088915514"

# Linux/Mac
export TWILIO_ACCOUNT_SID="ACxxxxx"
export TWILIO_AUTH_TOKEN="auth_token_here"
export TWILIO_PHONE_NUMBER="+918088915514"
```

### Issue 5: Database Error "table not found"

**Symptoms**: "no such table: students" error

**Causes**:
- Database not initialized
- database.db corrupted

**Solution**:
```python
# Reset database
from app import app, db, initialize_db
with app.app_context():
    db.create_all()
    initialize_db()
```

Or via web interface: Admin Dashboard → Reset Database

### Issue 6: 404 Errors on Templates

**Symptoms**: "TemplateNotFound" errors

**Causes**:
- templates/ folder missing
- Flask not finding template directory

**Solution**:
```bash
# Check structure
ls templates/
# Should show: base.html, login.html, etc.

# Verify Flask path
python -c "from flask import Flask; app = Flask(__name__, template_folder='templates'); print(app.template_folder)"
```

---

## Future Enhancements

### Planned Features

1. **Email Notifications**
   - Automated email to parents
   - HTML-formatted emails with company logo
   - Attachment: Confirmation letter

2. **SMS Notifications** (in addition to WhatsApp)
   - Fallback when WhatsApp unavailable
   - Text-only format for reliability
   - Twilio SMS integration

3. **Analytics Dashboard**
   - Placement statistics by company
   - Average package trends
   - Placement rate graphs
   - Class-wise performance

4. **Student Portal**
   - Login for students to view their profile
   - Update personal information
   - Download confirmation letters
   - View notification history

5. **Advanced Scheduling**
   - Schedule notifications for future dates
   - Batch notifications for multiple students
   - Recurring placement drives

6. **Multi-language UI**
   - Make entire dashboard available in 11 languages
   - Auto-detect language preference
   - Per-user language setting

7. **Document Management**
   - Cloud storage integration (AWS S3, Google Cloud)
   - Digital signing of confirmation letters
   - Document versioning

8. **Integration with External Systems**
   - GATE/CAT score linking
   - Resume database
   - Company recruitment portal API

9. **Mobile App**
   - Native Android/iOS app
   - Push notifications
   - Offline mode
   - Biometric authentication

10. **Advanced Reporting**
    - PDF report generation
    - Export to Excel
    - Customizable report templates
    - Email reports automatically

---

## Appendix

### Supported Mother Tongue Values

```
Input Format                Output Language Code
─────────────────────────────────────────────
"English" / "en"           → English (en)
"Hindi" / "hi"             → Hindi (hi)
"Kannada" / "kn" / "ka"    → Kannada (kn)
"Tamil" / "ta"             → Tamil (ta)
"Telugu" / "te"            → Telugu (te)
"Malayalam" / "ml"         → Malayalam (ml)
"Gujarati" / "gu"          → Gujarati (gu)
"Marathi" / "mr"           → Marathi (mr)
"Punjabi" / "pa"           → Punjabi (pa)
"Bengali" / "bn"           → Bengali (bn)
"Odia" / "or"              → Odia (or)

Native Scripts (if available):
────────────────────────────
ಕನ್ನಡ                    → Kannada (kn)
हिंदी                      → Hindi (hi)
தமிழ்                      → Tamil (ta)
తెలుగు                     → Telugu (te)
മലയാളം                    → Malayalam (ml)
ગુજરાતી                    → Gujarati (gu)
मराठी                      → Marathi (mr)
ਪੰਜਾਬੀ                    → Punjabi (pa)
বাংলা                     → Bengali (bn)
ଓଡ଼ିଆ                    → Odia (or)
```

### File Size Reference

```
File                           Size      Purpose
─────────────────────────────────────────────────
app.py                         ~45 KB    Main app
models.py                      ~7 KB     Database
translator.py                  ~11 KB    Translation
voice_generator.py             ~10 KB    Audio TTS
notification_generator.py      ~12 KB    Notification
whatsapp_automation.py         ~22 KB    WhatsApp bot
twilio_calling.py              ~7 KB     Phone calls
index.js                       ~17 KB    Node.js bot
database.db                    ~50 KB    SQLite data
static/audio/*.mp3             ~100-150 KB each   Voice files
node_modules/                  ~200 MB   npm packages
```

### Common Commands

```bash
# Start application
python app.py

# Install dependencies
pip install -r requirements.txt
npm install

# Reset database
python -c "from app import db, app; app.app_context().push(); db.drop_all(); db.create_all()"

# Check WhatsApp bot status
curl http://localhost:3000/health

# Generate a test voice message
python -c "from voice_generator import create_placement_notification_voice; create_placement_notification_voice('Test message', 'Kannada', 1)"

# List all students
python -c "from models import db, Student; from app import app; app.app_context().push(); print([s.full_name for s in Student.query.all()])"
```

---

## Conclusion

The **Placement Management System** is a comprehensive, production-ready solution for automating college placements. It combines a user-friendly web interface with powerful multilingual notification capabilities, enabling parents to receive placement updates instantly in their native language.

**Key Strengths**:
✅ Fully automated notification system  
✅ 11-language support (Indian languages)  
✅ Three notification types (WhatsApp, voice, calls)  
✅ Easy-to-use web interface  
✅ Secure, role-based access control  
✅ Minimal external dependencies  
✅ Extensible architecture  

For questions or issues, refer to the troubleshooting section or check the code comments in individual modules.

---

**Document Version**: 1.0  
**Last Updated**: December 8, 2025  
**Author**: AI Assistant  
**Status**: Complete & Production Ready ✅
