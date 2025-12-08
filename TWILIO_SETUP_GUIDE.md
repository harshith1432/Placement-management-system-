# Twilio Calling Integration Setup Guide

## Overview

The system now supports **Twilio phone call notifications** for placement alerts. This is completely separate from WhatsApp messaging and **does NOT affect existing WhatsApp functionality**.

- ✅ WhatsApp messages: **Working** (No Twilio needed)
- ✅ Voice note scripts: **Working** (No Twilio needed)
- 📞 Phone calls: **Requires Twilio** (Optional feature)

## Setup Steps

### Step 1: Install Twilio SDK

```bash
pip install twilio
```

### Step 2: Create Twilio Account

1. Go to [twilio.com](https://www.twilio.com)
2. Sign up for a free account
3. You'll get a **Free trial account** with $15 credit

### Step 3: Get Your Twilio Credentials

From your Twilio Console:

1. **Account SID** - Found in your Twilio Console Dashboard
   - Looks like: `ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`
   
2. **Auth Token** - Also in your Dashboard
   - Looks like: `1234567890abcdef1234567890abcdef`
   
3. **Twilio Phone Number** - Get a phone number
   - Go to **Phone Numbers** → **Manage Numbers**
   - Click **Get a Twilio Number**
   - Select your country (India)
   - Choose a phone number
   - Format: `+918XXXXXXXXXX` (with country code)

### Step 4: Set Environment Variables

#### On Linux/Mac:
```bash
export TWILIO_ACCOUNT_SID="ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
export TWILIO_AUTH_TOKEN="1234567890abcdef1234567890abcdef"
export TWILIO_PHONE_NUMBER="+918088915514"
```

#### On Windows (PowerShell):
```powershell
$env:TWILIO_ACCOUNT_SID="ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
$env:TWILIO_AUTH_TOKEN="1234567890abcdef1234567890abcdef"
$env:TWILIO_PHONE_NUMBER="+918088915514"
```

#### Using .env file:
Create a `.env` file in your project directory:
```
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=1234567890abcdef1234567890abcdef
TWILIO_PHONE_NUMBER=+918088915514
```

Then load it in your Python code:
```python
from dotenv import load_dotenv
load_dotenv()
```

### Step 5: Test Configuration

Run the test script:
```bash
python test_twilio_integration.py
```

Expected output:
```
[CALLING] [OK] Twilio configured - phone calls enabled
[RESULT] Twilio available: True
[STATUS] Twilio available: True
[STATUS] WhatsApp messages: WORKING (not affected by Twilio)
[STATUS] Phone calls: READY
```

## Usage

### Generate Notifications with Twilio Support

```python
from notification_generator import generate_placement_notifications

notifications = generate_placement_notifications(
    student_name="Harshith D",
    company_name="Google",
    package="25",
    mother_tongue="Kannada"
)

# Check if calls are enabled
if notifications['call_enabled']:
    print("Phone calls enabled - ready to send calls")
    print(f"Call script: {notifications['call_script']}")
```

### Make a Phone Call

```python
from whatsapp_automation import send_placement_call_with_twilio

# Send a call to parent
result = send_placement_call_with_twilio(
    parent_phone="+918088915514",
    call_script="Congratulations! Your child has been placed at Google with 25 LPA package.",
    student_name="Harshith D",
    company_name="Google"
)

if result['success']:
    print(f"Call sent successfully!")
    print(f"Call SID: {result['call_sid']}")
else:
    print(f"Call failed: {result['error']}")
```

### Complete Integration Example

```python
from notification_generator import generate_placement_notifications
from whatsapp_automation import (
    send_placement_whatsapp,
    send_placement_call_with_twilio
)

# Step 1: Get all notifications (WhatsApp + Call)
notifications = generate_placement_notifications(
    student_name="Harshith D",
    company_name="Google",
    package="25",
    mother_tongue="Kannada"
)

# Step 2: Send WhatsApp message (always works)
student_data = {
    'full_name': 'Harshith D',
    'parent_name': 'Parent Name',
    'parent_phone': '+918088915514',
    'company_name': 'Google',
    'package': '25',
    'mother_tongue': 'Kannada',
    'id': 1
}

whatsapp_result = send_placement_whatsapp(student_data)
print(f"WhatsApp sent: {whatsapp_result['text_sent']}")

# Step 3: Send phone call (only if Twilio available)
if notifications['call_enabled']:
    call_result = send_placement_call_with_twilio(
        parent_phone=student_data['parent_phone'],
        call_script=notifications['call_script'],
        student_name=student_data['full_name'],
        company_name=student_data['company_name']
    )
    print(f"Call sent: {call_result['success']}")
else:
    print("Phone calls not available (WhatsApp still working)")
```

## Features

### Kannada Call Script
```
ನಮಸ್ಕಾರ. ಇದು ಕಾಲೇಜ್ ಪ್ಲೇಸ್‌ಮೆಂಟ್ ವಿಭಾಗದಿಂದ ಒಂದು ಸುವರ್ತನೆಯಾಗಿದೆ. 
ನಿಮ್ಮ ಪುತ್ರ ಪುತ್ರಿ Harshith D ಅವರು Google ನಲ್ಲಿ 25 ಲಕ್ಷಗಳ 
ಸಂಪ್ರದಾಯದೊಂದಿಗೆ ನೇಮಕಾತಿ ಪಡೆದಿದ್ದಾರೆ. 
ನಿಮ್ಮೆಲ್ಲರಿಗೂ ಹಾರ್ದಿಕ ಅಭಿನಂದನೆಗಳು. ಧನ್ಯವಾದ!
```

The call will:
1. Read the notification message in the student's mother tongue
2. Automatically include student name, company, and package
3. Add polite closing message
4. Hangup gracefully

### Supported Languages for Calls
- Kannada (ಕನ್ನಡ)
- Hindi (हिंदी)
- Tamil (தமிழ்)
- Telugu (తెలుగు)
- Malayalam (മലയാളം)
- Gujarati (ગુજરાતી)
- Marathi (मराठी)
- Punjabi (ਪੰਜਾਬੀ)
- Bengali (বাংলা)
- Odia (ଓଡ଼ିଆ)
- English

## Free Trial Benefits

Twilio's free trial includes:
- **$15 credit** (enough for ~750 calls in India)
- Full API access
- All features available
- Expires after 30 days or when credit runs out

## Pricing

After free trial:
- **India phone calls**: ~$0.02 per minute
- **Incoming calls**: Inbound calls typically free
- **SMS**: If using, ~₹0.50 per SMS

## Important Notes

1. **WhatsApp Still Works Without Twilio**
   - If Twilio is not configured, WhatsApp messages and voice notes will still work perfectly
   - Only phone calls will be disabled

2. **Phone Numbers**
   - Parent phone must be in format: `+918088915514`
   - Or just `8088915514` (will be auto-formatted)
   - Must be valid mobile number in India

3. **Call Duration**
   - Calls automatically end after the script is read
   - Typical call: 30-60 seconds

4. **Error Handling**
   - If Twilio fails, gracefully falls back to WhatsApp only
   - All errors are logged and reported

## Troubleshooting

### "Twilio not configured" Error
- Verify all 3 environment variables are set
- Check they don't have extra spaces
- Credentials are case-sensitive

### "Invalid Phone Number" Error
- Phone number must start with `+91` for India
- Must be a valid mobile number (10 digits)
- Example: `+918088915514`

### Call Not Going Through
- Check your Twilio account has credits
- Verify parent phone number is correct
- Parent may need to accept calls from new number on first attempt
- Check Twilio console for detailed error logs

### "twilio library not installed" Error
```bash
pip install twilio
```

## Verification

Check that everything works:

```bash
# Test Twilio configuration
python test_twilio_integration.py

# Should output:
# [OK] Twilio available: True
# [OK] WhatsApp messages: WORKING
# [OK] Phone calls: READY
```

## Architecture

```
Notification System
├── WhatsApp Messages (Independent)
│   ├── translator.py (always works)
│   └── whatsapp_automation.py (always works)
│
├── Voice Scripts (Independent)
│   ├── notification_generator.py
│   └── voice_generator.py
│
└── Phone Calls (Optional - Twilio only)
    ├── notification_generator.py (call_script generation)
    ├── twilio_calling.py (Twilio API integration)
    └── whatsapp_automation.py (wrapper function)
```

**Important**: The phone call feature is completely optional and modular. If Twilio is not configured, the entire system continues to work without any impact.

---

**Status**: ✅ System ready for Twilio integration
**WhatsApp Impact**: ✅ None - completely unaffected
**Setup Time**: ~5 minutes
