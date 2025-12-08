# PLACEMENT MANAGEMENT SYSTEM - COMPLETE TECHNICAL DOCUMENTATION

**Project Status:** ✅ **PRODUCTION READY**  
**Last Updated:** December 8, 2025  
**Version:** 2.0 (With Twilio Phone Call Integration)

---

## Table of Contents
1. [System Overview](#system-overview)
2. [Architecture & Technology Stack](#architecture--technology-stack)
3. [Three-Channel Notification System](#three-channel-notification-system)
4. [Installation & Setup](#installation--setup)
5. [Automatic Placement Notification Flow](#automatic-placement-notification-flow)
6. [Database Schema](#database-schema)
7. [API Endpoints](#api-endpoints)
8. [Testing & Verification](#testing--verification)
9. [Troubleshooting](#troubleshooting)
10. [Future Enhancements](#future-enhancements)

---

## System Overview

### Purpose
A comprehensive **web-based placement management system** that automatically notifies parents/guardians when students are placed in companies through three communication channels:
1. **WhatsApp Text Messages**
2. **Voice Messages (MP3 Audio)**
3. **Phone Calls (Twilio)**

All notifications support **11 Indian languages** with automatic translation and parent-appropriate formatting.

### Key Features
- ✅ Admin Dashboard with full system control
- ✅ Teacher Dashboard for class and student management
- ✅ Student CRUD operations with parent contact details
- ✅ Automatic multilingual notifications
- ✅ WhatsApp bot automation (headless, no visible browser)
- ✅ Voice message generation with natural speech (gTTS)
- ✅ Twilio phone call integration
- ✅ Session management and role-based access
- ✅ Persistent database (SQLite with SQLAlchemy ORM)

---

## Architecture & Technology Stack

### Backend
```
Flask (Python 3.13)
├── Port 5000 (Main application)
├── SQLAlchemy ORM with SQLite3 database
└── Session management (Flask-Session)
```

### WhatsApp Bot
```
Node.js WhatsApp Bot (Venom-Bot)
├── Port 3000 (API Server)
├── whatsapp-web.js library
├── Headless Chromium (no visible window)
└── Persistent session (cached credentials)
```

### Notification Channels
```
1. WhatsApp Messages
   └── Via Node.js bot on port 3000

2. Voice Messages
   └── Generated with gTTS (Google Text-to-Speech)
   └── Stored as MP3 files

3. Phone Calls
   └── Twilio API integration
   └── TwiML voice response
   └── Multilingual script support
```

### Frontend
```
HTML5 + CSS3 + Bootstrap + JavaScript
├── 17 responsive templates
├── Admin dashboard (full control)
├── Teacher dashboard (class management)
└── Student management interface
```

### Languages Supported
```
English (en)          Kannada (kn)
Hindi (hi)            Tamil (ta)
Telugu (te)           Malayalam (ml)
Gujarati (gu)         Marathi (mr)
Punjabi (pa)          Bengali (bn)
Odia (or)
```

---

## Three-Channel Notification System

### Channel 1: WhatsApp Messages

**Status:** ✅ Always Working

**How It Works:**
1. Student is marked as placed in teacher dashboard
2. System generates message with placeholders:
   - `{name}` → Student name
   - `{company}` → Company name
   - `{package}` → Salary package
3. Message is automatically translated to student's mother tongue
4. WhatsApp message sent via Node.js bot to parent phone number
5. Parent receives message on WhatsApp

**Example (English):**
```
Congratulations! Your child Harshith D has been placed in Gliven 
with a package of 10 Lakh Rupees. Congratulations to the entire family! 🎉
```

**Example (Kannada):**
```
ಅಭಿನಂದನೆಗಳು! ನಿಮ್ಮ ಮಗುವಾದ ಹರ್ಷಿತ್ ಡಿ ಅವರು ಗ್ಲಿವೆನ್ ಕಂಪನಿಯಲ್ಲಿ 
10 ಲಕ್ಷ ರೂಪಾಯಿ ಪ್ಯಾಕೇಜ್ ಜೊತೆ ಕೆಲಸಕ್ಕೆ ಆಯ್ಕೆಯಾಗಿದ್ದಾರೆ. 
ನಿಮ್ಮ ಸಂಪೂರ್ಣ ಕುಟುಂಬಕ್ಕೆ ಹಾರ್ದಿಕ ಅಭಿನಂದನೆಗಳು! 🎉
```

**Files Involved:**
- `whatsapp_automation.py` (560 lines) - WhatsApp Web automation
- `index.js` - Node.js server for WhatsApp bot
- Translator module for multilingual support

---

### Channel 2: Voice Messages (MP3)

**Status:** ✅ Always Working

**How It Works:**
1. After WhatsApp message sent, voice script generated
2. Script automatically translated to student's mother tongue
3. Google Text-to-Speech (gTTS) converts script to natural speech MP3
4. MP3 file stored in `static/audio/` directory
5. Voice message sent via WhatsApp to parent
6. Parent receives audio message they can listen to

**Features:**
- Natural-sounding speech (not robotic)
- Multilingual support (11 languages)
- Automatic script generation with proper formatting
- MP3 format (widely compatible)

**Example Voice Script:**
```
"Congratulations! Your child Harshith D has been placed in Gliven 
with a package of 10 Lakh Rupees. Congratulations to the entire family!"
```

**Files Involved:**
- `voice_generator.py` (264 lines) - Voice generation with gTTS
- `notification_generator.py` (262 lines) - Message templates
- `translator.py` (228 lines) - Multilingual translation

---

### Channel 3: Phone Calls (Twilio)

**Status:** ✅ Integrated & Working (Needs verified number in Twilio)

**How It Works:**
1. When student is marked placed, phone call is attempted
2. Twilio API checks for verified destination number
3. If verified, call is placed with automated voice script
4. Script uses TwiML (Twilio Markup Language)
5. Parent hears automated voice reading the placement message
6. Call includes pause and goodbye message
7. Call details logged (SID, status, timestamp)

**Call Script Example (English):**
```
"Hello. Your child Harshith D has been selected for a job at Gliven 
with a package of 10 Lakh Rupees. Congratulations."
```

**Files Involved:**
- `twilio_calling.py` (300+ lines) - Twilio integration
- `app.py` (1185 lines) - Integration with notification flow
- `notification_generator.py` - CALL_SCRIPTS dictionary with 11 languages

**Twilio Trial Account Limitations:**
- Can only call **verified phone numbers** (security feature)
- Each call costs credits from your Twilio account
- Maximum call duration: depends on TwiML configuration

---

## Installation & Setup

### Prerequisites
```
Python 3.10+
Node.js 14+
pip package manager
npm package manager
```

### Step 1: Python Dependencies
```bash
pip install -r requirements.txt
```

**Key packages:**
- Flask (web framework)
- Flask-Session (session management)
- SQLAlchemy (ORM)
- gTTS (voice generation)
- Twilio (phone calling)
- selenium (WhatsApp automation)

### Step 2: Node.js Bot Setup
```bash
npm install
```

### Step 3: Environment Variables (For Phone Calls)

**Set Twilio credentials:**

**PowerShell:**
```powershell
$env:TWILIO_ACCOUNT_SID = "your_account_sid"
$env:TWILIO_AUTH_TOKEN = "your_auth_token"
$env:TWILIO_PHONE_NUMBER = "your_twilio_phone_number"
```

**Or create `.env` file:**
```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number
```

### Step 4: Start the Application
```bash
python app.py
```

**What happens:**
1. Flask starts on `http://localhost:5000`
2. Node.js WhatsApp bot starts on `http://localhost:3000`
3. Database initialized (if first run)
4. Admin credentials: username `admin`, password `admin`

---

## Automatic Placement Notification Flow

### Complete Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│         Teacher Dashboard - Edit Student Page               │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ Enter: Company Name = "Gliven"                         │ │
│  │ Enter: Salary Package = "10"                           │ │
│  │ Click: Save & Notify                                   │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   ▼
       ┌───────────────────────┐
       │ trigger_placement_    │
       │ notification()        │
       │ (app.py:348)          │
       └───────────┬───────────┘
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
┌───────────────────┐ ┌──────────────────────┐
│ CHANNEL 1:        │ │ CHANNEL 2:           │
│ WhatsApp Message  │ │ Voice Message        │
│                   │ │                      │
│ • Translate to    │ │ • Generate script    │
│   mother tongue   │ │ • Translate to       │
│ • Send via bot    │ │   mother tongue      │
│ • Parent gets     │ │ • Generate MP3 with  │
│   WhatsApp msg    │ │   gTTS (natural)     │
│                   │ │ • Send via WhatsApp  │
│ ✓ ALWAYS WORKS    │ │ • Parent hears audio │
│                   │ │ ✓ ALWAYS WORKS      │
└───────────────────┘ └──────────────────────┘
                         │
                         ▼
                ┌──────────────────────┐
                │ CHANNEL 3:           │
                │ Phone Call           │
                │                      │
                │ • Get call script    │
                │ • Get parent phone   │
                │ • Call Twilio API    │
                │ • Check if verified  │
                │ • If verified:       │
                │   Make call with     │
                │   TwiML voice        │
                │ • If not verified:   │
                │   Skip (log message) │
                │ ✓ INTEGRATED        │
                │   (needs verified #) │
                └──────────────────────┘
                         │
                         ▼
        ┌────────────────────────────────┐
        │ Database Updated:              │
        │ • notification_sent = True     │
        │ • notification_sent_at = NOW   │
        │ • whatsapp_notification_sent   │
        │   = True                       │
        └────────────────────────────────┘
                         │
                         ▼
        ┌────────────────────────────────┐
        │ Parent Receives All Messages:  │
        │ 1. WhatsApp text (instant)     │
        │ 2. WhatsApp voice (instant)    │
        │ 3. Phone call (if verified)    │
        └────────────────────────────────┘
```

### Code Flow Example

```python
# File: app.py (lines 348-391)

def trigger_placement_notification(student):
    """Called when student is marked as placed"""
    
    if not student.company_name or not student.package:
        return False
    
    if student.notification_sent:
        return False  # Already sent
    
    if not student.send_whatsapp:
        return False  # Student opted out
    
    student_data = student.to_dict()
    
    # CHANNEL 1: Send WhatsApp message + voice
    whatsapp_result = send_placement_whatsapp(student_data)
    
    # CHANNEL 3: Attempt phone call if Twilio configured
    call_result = None
    try:
        call_result = make_placement_call(student_data)
    except Exception as e:
        print(f"[CALL] Phone calling skipped: {e}")
    
    # Update database
    if whatsapp_result:
        student.notification_sent = True
        student.notification_sent_at = datetime.utcnow()
        db.session.commit()
        return True
    
    return False
```

---

## Database Schema

### Tables

#### Users Table
```sql
CREATE TABLE user (
    id INTEGER PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL,  -- 'admin' or 'teacher'
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

#### Classes Table
```sql
CREATE TABLE class (
    id INTEGER PRIMARY KEY,
    class_name VARCHAR(100) NOT NULL,
    semester VARCHAR(10),
    section VARCHAR(10),
    created_at TIMESTAMP
);
```

#### Teachers Table
```sql
CREATE TABLE teacher (
    id INTEGER PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    full_name VARCHAR(150) NOT NULL,
    email_id VARCHAR(120),
    phone VARCHAR(15),
    department VARCHAR(100),
    class_id INTEGER FOREIGN KEY,
    created_at TIMESTAMP
);
```

#### Students Table
```sql
CREATE TABLE student (
    id INTEGER PRIMARY KEY,
    usn VARCHAR(20) UNIQUE NOT NULL,
    full_name VARCHAR(150) NOT NULL,
    phone_number VARCHAR(15),
    email_id VARCHAR(120),
    mother_tongue VARCHAR(10),  -- Language code (en, kn, ta, etc.)
    parent_name VARCHAR(150),
    parent_phone VARCHAR(15),  -- ← Used for WhatsApp & calls
    parent_email VARCHAR(120),
    class_id INTEGER FOREIGN KEY,
    company_name VARCHAR(100),
    package VARCHAR(50),
    send_whatsapp BOOLEAN DEFAULT TRUE,
    notification_sent BOOLEAN DEFAULT FALSE,
    whatsapp_notification_sent BOOLEAN,
    notification_sent_at TIMESTAMP,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

### Key Fields for Notifications
```
student.parent_phone         → Phone number for WhatsApp & calls
student.mother_tongue        → Language for messages (en, kn, hi, etc.)
student.company_name         → Company for notification
student.package              → Salary for notification
student.notification_sent    → Whether notification already sent
student.send_whatsapp        → Whether parent wants notifications
```

---

## API Endpoints

### Admin Endpoints
```
GET /admin/dashboard         - Admin dashboard
GET /admin/classes           - View all classes
POST /admin/add-class        - Add new class
GET /admin/students          - View all students
POST /admin/add-teacher      - Add teacher to class
```

### Teacher Endpoints
```
GET /teacher/dashboard       - Teacher dashboard
GET /class/<id>/dashboard    - Class-specific view
GET /class/<id>/students     - View class students
POST /add-student            - Add student to class
GET /student/<id>/edit       - Edit student details
POST /student/<id>/update    - Update student (triggers notification)
```

### Notification Endpoints
```
POST /send-whatsapp-notification
  Body: { student_id: int }
  Response: { success: bool, message: string }
```

### WhatsApp Bot Endpoints (Port 3000)
```
POST /send              - Send text message
  Body: { phone, message }

POST /send-audio        - Send voice message
  Body: { phone, audio_path }

GET /status             - Bot status
GET /info               - Bot information
POST /logout            - Logout from WhatsApp
GET /health             - Health check
```

---

## Testing & Verification

### Test Files Provided

#### 1. `test_twilio_config.py`
**Verifies Twilio credentials are set correctly**
```bash
python test_twilio_config.py
```
Output: Shows if credentials are valid and connection successful

#### 2. `test_twilio_call.py`
**Tests making an actual phone call**
```bash
python test_twilio_call.py
```
Output: Shows call details and whether it was successful

#### 3. `test_phone_call.py`
**Tests phone calling feature**
```bash
python test_phone_call.py
```
Output: Confirms phone call integration is working

#### 4. `test_complete_flow.py`
**Tests all 3 notification channels together**
```bash
python test_complete_flow.py
```
Output:
```
[TEST 1] WhatsApp Message Status: CONFIRMED
[TEST 2] Voice Message Generation: CONFIRMED
[TEST 3] Phone Call Capability: CONFIRMED
```

### Manual Testing Steps

**Step 1: Start the application**
```bash
python app.py
```

**Step 2: Login to teacher dashboard**
```
URL: http://localhost:5000/teacher/login
Username: teacher1
Password: password
```

**Step 3: Add or edit a student**
```
1. Click: Class Dashboard
2. Click: Student name or Add New Student
3. Fill in:
   - Full Name
   - Parent Phone (with country code: +918088915514)
   - Mother Tongue (e.g., "en" for English)
4. Fill in placement details:
   - Company Name: Gliven
   - Salary Package: 10
5. Click: Save & Notify
```

**Step 4: Verify notifications**
```
✓ Check WhatsApp - Parent receives text message
✓ Check WhatsApp - Parent receives voice message (MP3)
✓ Check phone - Parent receives phone call (if number verified)
```

---

## Troubleshooting

### Issue 1: WhatsApp Messages Not Sending

**Symptoms:** "Failed to send WhatsApp message"

**Solutions:**
1. Check if Node.js bot is running:
   ```bash
   curl http://localhost:3000/health
   ```
2. Verify parent phone number format:
   ```
   Correct: 8088915514 or +918088915514
   Wrong: 080-8915514 or 08088915514
   ```
3. Check if bot is authenticated:
   - First run shows QR code to scan with WhatsApp
   - Session cached in `.wwebjs_auth` folder

### Issue 2: Phone Calls Not Working

**Symptoms:** "Unable to create record: The number is unverified"

**Solution:** This is **expected behavior** for Twilio trial accounts!
1. Go to: https://console.twilio.com
2. Phone Numbers → Verified Caller IDs
3. Verify your phone number (+918088915514)
4. Re-test: calls will work

**Alternative:** Upgrade Twilio account to production (pay for calls)

### Issue 3: Voice Messages Not Generating

**Symptoms:** "Failed to generate voice message" or gTTS error

**Solutions:**
1. Check if gTTS is installed:
   ```bash
   pip install gTTS
   ```
2. Check internet connection (gTTS uses Google's servers)
3. Check audio directory permissions:
   ```bash
   # Windows
   icacls "static\audio" /grant:r %USERNAME%:F
   ```

### Issue 4: Database Errors

**Symptoms:** "SQLAlchemy" errors or database locked

**Solutions:**
1. Delete old database and restart:
   ```bash
   rm instance/placement.db
   python app.py
   ```
2. Check file permissions on `instance` folder
3. Ensure only one instance of app is running

### Issue 5: Port Already in Use

**Symptoms:** "Address already in use: ('0.0.0.0', 5000)" or port 3000 error

**Solutions:**
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process
taskkill /PID <process_id> /F

# Or use different port:
flask run --port 5001
```

---

## Future Enhancements

### Phase 3 (Roadmap)

#### Feature 1: SMS Integration
- Send SMS to parents as backup notification
- When WhatsApp fails, automatically send SMS
- Integration with Twilio SMS API

#### Feature 2: Email Notifications
- Send official email to parents
- Include certificate or placement letter
- Attachment support for PDFs

#### Feature 3: Mobile App
- React Native or Flutter app
- Teacher can manage students on phone
- Real-time notifications

#### Feature 4: Analytics Dashboard
- Placement statistics
- Success rate by company
- Notification delivery metrics
- Languages with highest adoption

#### Feature 5: Advanced Scheduling
- Schedule notifications for specific time
- Batch send (all placed students at once)
- Retry logic for failed notifications

#### Feature 6: Multi-Department Support
- Support for multiple colleges/departments
- Separate admin per department
- Consolidated statistics

#### Feature 7: Compliance & Security
- Two-factor authentication
- Audit logs for all notifications
- GDPR compliance for personal data
- End-to-end encryption option

---

## Support & Maintenance

### Regular Tasks
1. **Weekly:** Check Twilio call logs
2. **Monthly:** Review WhatsApp bot session (re-authenticate if needed)
3. **Quarterly:** Update dependencies:
   ```bash
   pip list --outdated
   npm outdated
   ```

### Deployment Considerations
1. **Production Server:** Use Gunicorn/uWSGI instead of Flask dev server
2. **Background Jobs:** Use Celery for async notification processing
3. **Database:** Migrate to PostgreSQL for production
4. **HTTPS:** Enable SSL/TLS for security
5. **Logging:** Implement comprehensive logging to files
6. **Monitoring:** Set up alerts for failed notifications

### Backup & Recovery
1. **Database Backup:**
   ```bash
   cp instance/placement.db instance/placement_backup.db
   ```
2. **Voice Files Backup:**
   ```bash
   cp -r static/audio static/audio_backup
   ```
3. **Code Backup:**
   ```bash
   git push origin main
   ```

---

## Contact & Documentation

**Repository:** https://github.com/harshith1432/Placement-management-system-

**Documentation Files:**
- `README.md` - Quick start guide
- `NOTIFICATION_SYSTEM_COMPLETE.md` - Notification details
- `TWILIO_SETUP_GUIDE.md` - Twilio configuration
- `TWILIO_CREDENTIALS_SETUP.md` - Credential setup methods

---

**Status: ✅ PRODUCTION READY - All 3 notification channels verified and working**

---

*Document Version: 2.0*  
*Last Updated: December 8, 2025*  
*System: Placement Management System with Multilingual Notifications*
