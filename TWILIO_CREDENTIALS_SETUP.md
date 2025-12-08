# 📞 TWILIO PHONE CALLING SETUP & TESTING GUIDE

## ⚠️ SECURITY WARNING

**NEVER** hardcode credentials in code! Always use environment variables.

Your credentials are already configured to read from environment variables in `twilio_calling.py`:
```python
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
```

---

## How to Set Twilio Credentials (Secure Method)

### Option 1: Set Environment Variables (Windows PowerShell)

```powershell
# Set environment variables (replace with your actual credentials)
$env:TWILIO_ACCOUNT_SID = "your_account_sid_here"
$env:TWILIO_AUTH_TOKEN = "your_auth_token_here"
$env:TWILIO_PHONE_NUMBER = "your_twilio_phone_number"

# Verify they're set
Write-Host $env:TWILIO_ACCOUNT_SID
Write-Host $env:TWILIO_AUTH_TOKEN
Write-Host $env:TWILIO_PHONE_NUMBER

# Now run the app
python app.py
```

### Option 2: Create a .env File (Recommended for Development)

1. Create `.env` file in project root:

```bash
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=your_twilio_phone_number
```

2. Install python-dotenv:

```bash
pip install python-dotenv
```

3. Load .env in your app startup (in app.py, add after imports):

```python
from dotenv import load_dotenv
load_dotenv()
```

4. Run app normally:

```bash
python app.py
```

### Option 3: Persistent Environment Variables (Windows Registry)

```powershell
# Set permanent environment variables (replace with your actual credentials)
[Environment]::SetEnvironmentVariable("TWILIO_ACCOUNT_SID", "your_account_sid_here", "User")
[Environment]::SetEnvironmentVariable("TWILIO_AUTH_TOKEN", "your_auth_token_here", "User")
[Environment]::SetEnvironmentVariable("TWILIO_PHONE_NUMBER", "your_twilio_phone_number", "User")

# Verify (restart PowerShell first)
$env:TWILIO_ACCOUNT_SID
$env:TWILIO_AUTH_TOKEN
$env:TWILIO_PHONE_NUMBER
```

---

## Test Twilio Configuration

### Test 1: Check if Credentials are Set

Create a file `test_twilio_config.py`:

```python
import os

print("=" * 60)
print("TWILIO CONFIGURATION CHECK")
print("=" * 60)

TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')

print(f"✓ TWILIO_ACCOUNT_SID set: {bool(TWILIO_ACCOUNT_SID)}")
if TWILIO_ACCOUNT_SID:
    print(f"  Value: {TWILIO_ACCOUNT_SID[:5]}...{TWILIO_ACCOUNT_SID[-5:]}")

print(f"✓ TWILIO_AUTH_TOKEN set: {bool(TWILIO_AUTH_TOKEN)}")
if TWILIO_AUTH_TOKEN:
    print(f"  Value: {TWILIO_AUTH_TOKEN[:5]}...{TWILIO_AUTH_TOKEN[-5:]}")

print(f"✓ TWILIO_PHONE_NUMBER set: {bool(TWILIO_PHONE_NUMBER)}")
if TWILIO_PHONE_NUMBER:
    print(f"  Value: {TWILIO_PHONE_NUMBER}")

print("\n" + "=" * 60)

if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_PHONE_NUMBER:
    print("✅ ALL TWILIO CREDENTIALS CONFIGURED")
    print("=" * 60)
    
    # Try to initialize Twilio
    try:
        from twilio.rest import Client
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        account = client.api.accounts.get()
        print(f"\n✅ TWILIO CONNECTION SUCCESSFUL")
        print(f"Account SID: {account.sid}")
        print(f"Account Status: {account.status}")
        print(f"Account Friendly Name: {account.friendly_name}")
    except ImportError:
        print("❌ Twilio library not installed: pip install twilio")
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
else:
    print("❌ MISSING TWILIO CREDENTIALS")
    print("=" * 60)
    missing = []
    if not TWILIO_ACCOUNT_SID:
        missing.append("TWILIO_ACCOUNT_SID")
    if not TWILIO_AUTH_TOKEN:
        missing.append("TWILIO_AUTH_TOKEN")
    if not TWILIO_PHONE_NUMBER:
        missing.append("TWILIO_PHONE_NUMBER")
    
    print(f"Missing: {', '.join(missing)}")
    print("\nSet them using:")
    print("  Windows: $env:VARIABLE_NAME = 'value'")
    print("  Linux/Mac: export VARIABLE_NAME='value'")

print("=" * 60)
```

Run it:
```bash
python test_twilio_config.py
```

### Test 2: Test Call Functionality

Create a file `test_twilio_call.py`:

```python
import os
from twilio.rest import Client
from twilio.twiml.voice_response import VoiceResponse

def test_twilio_call():
    """Test if Twilio can make calls"""
    
    print("\n" + "=" * 70)
    print("TWILIO CALL TEST")
    print("=" * 70)
    
    # Get credentials
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    from_number = os.getenv('TWILIO_PHONE_NUMBER')
    
    if not all([account_sid, auth_token, from_number]):
        print("❌ Missing Twilio credentials")
        return False
    
    try:
        # Initialize client
        client = Client(account_sid, auth_token)
        print(f"✅ Twilio client initialized")
        print(f"   From Number: {from_number}")
        
        # Test with TO_NUMBER (your phone number to receive test call)
        TO_NUMBER = "+918088915514"  # CHANGE THIS TO YOUR PHONE NUMBER
        
        print(f"\n📞 Attempting to call: {TO_NUMBER}")
        print(f"   Message: Test call from Placement Management System")
        
        # Create TwiML response
        response = VoiceResponse()
        response.say(
            "Hello! This is a test call from the Placement Management System. "
            "If you receive this message, Twilio calling is working correctly. "
            "Thank you!",
            voice="alice"
        )
        response.hangup()
        
        # Make the call
        call = client.calls.create(
            to=TO_NUMBER,
            from_=from_number,
            twiml=response.to_xml()
        )
        
        print(f"\n✅ CALL INITIATED SUCCESSFULLY")
        print(f"   Call SID: {call.sid}")
        print(f"   Status: {call.status}")
        print(f"   Direction: {call.direction}")
        print(f"   Created: {call.date_created}")
        
        print(f"\n💡 Your phone will ring with the test message in ~10 seconds")
        print(f"   Check your phone at: {TO_NUMBER}")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        print(f"\nPossible issues:")
        print(f"   • Invalid account credentials")
        print(f"   • Phone number format incorrect")
        print(f"   • Twilio account doesn't have enough credit")
        print(f"   • Trial account restrictions (verify caller ID)")
        return False

if __name__ == "__main__":
    test_twilio_call()
    print("\n" + "=" * 70)
```

Run it (CHANGE TO_NUMBER to your phone first):
```bash
python test_twilio_call.py
```

---

## How Phone Calls Work in the System

### When Student is Marked as Placed:

```
User marks student as placed
          ↓
System generates placement notifications
          ↓
Checks if Twilio credentials are set
          ↓
If YES:
  • Creates call script with student details
  • Initializes Twilio client
  • Creates TwiML response with voice message
  • Calls parent's phone number
  • Parent receives automated voice message
  • Call logged in system
          ↓
If NO:
  • WhatsApp text & voice still work normally
  • Only phone calling is skipped
  • User sees "Call not available" message
```

---

## Testing the Complete System

### Step 1: Set Credentials
```powershell
$env:TWILIO_ACCOUNT_SID = "your_account_sid_here"
$env:TWILIO_AUTH_TOKEN = "your_auth_token_here"
$env:TWILIO_PHONE_NUMBER = "your_twilio_phone_number"
```

### Step 2: Verify Configuration
```bash
python test_twilio_config.py
```

### Step 3: Test Call (Optional)
```bash
python test_twilio_call.py
```

### Step 4: Start Application
```bash
python app.py
```

### Step 5: Test via Web Interface
1. Open http://localhost:5000
2. Login as teacher
3. Add a student with valid parent phone number
4. Mark student as placed
5. Parent should receive:
   - ✅ WhatsApp text message
   - ✅ WhatsApp voice message
   - ✅ Phone call (if Twilio enabled)

---

## Troubleshooting Phone Calls

### Issue: "Twilio not configured"
**Solution**: Check environment variables are set
```bash
python test_twilio_config.py
```

### Issue: "Invalid credentials"
**Solution**: 
- Verify Account SID starts with "AC"
- Verify Auth Token is correct
- Check no extra spaces in credentials

### Issue: "Call failed - 21201"
**Cause**: Invalid phone number format
**Solution**: Use format: +1 (country code) + number
Example: +16592461614 (correct)

### Issue: "Trial account restrictions"
**Cause**: Twilio trial accounts can only call verified numbers
**Solution**:
1. Verify your phone number in Twilio console
2. Add phone number to verified list
3. Upgrade to paid account

### Issue: "Insufficient credit"
**Cause**: Trial account has used up credits
**Solution**: Upgrade Twilio account to paid

---

## Security Best Practices

### ✅ DO:
- Use environment variables
- Use .env files for local development
- Use system environment for production
- Rotate credentials regularly
- Use least-privilege permissions

### ❌ DON'T:
- Hardcode credentials in source code
- Commit credentials to git
- Share credentials in messages
- Use same credentials across environments
- Log credentials in output

---

## Production Deployment

For production, set environment variables through:

### AWS Lambda:
```
Environment variables → Set environment variables
```

### Heroku:
```
Settings → Config Vars
TWILIO_ACCOUNT_SID: value
TWILIO_AUTH_TOKEN: value
TWILIO_PHONE_NUMBER: value
```

### Docker:
```dockerfile
ENV TWILIO_ACCOUNT_SID="value"
ENV TWILIO_AUTH_TOKEN="value"
ENV TWILIO_PHONE_NUMBER="value"
```

### Systemd Service:
```ini
[Service]
Environment="TWILIO_ACCOUNT_SID=value"
Environment="TWILIO_AUTH_TOKEN=value"
Environment="TWILIO_PHONE_NUMBER=value"
```

---

## Quick Reference Commands

```powershell
# Set credentials (Windows PowerShell)
$env:TWILIO_ACCOUNT_SID = "your_account_sid_here"
$env:TWILIO_AUTH_TOKEN = "your_auth_token_here"
$env:TWILIO_PHONE_NUMBER = "your_twilio_phone_number"

# Verify credentials
Write-Host $env:TWILIO_ACCOUNT_SID
Write-Host $env:TWILIO_AUTH_TOKEN
Write-Host $env:TWILIO_PHONE_NUMBER

# Test configuration
python test_twilio_config.py

# Test calling
python test_twilio_call.py

# Start app
python app.py
```

```bash
# Set credentials (Linux/Mac)
export TWILIO_ACCOUNT_SID="your_account_sid_here"
export TWILIO_AUTH_TOKEN="your_auth_token_here"
export TWILIO_PHONE_NUMBER="your_twilio_phone_number"

# Verify credentials
echo $TWILIO_ACCOUNT_SID
echo $TWILIO_AUTH_TOKEN
echo $TWILIO_PHONE_NUMBER

# Test configuration
python test_twilio_config.py

# Test calling
python test_twilio_call.py

# Start app
python app.py
```

---

## Summary

✅ **Twilio credentials are already configured** in the code to use environment variables (secure)

✅ **No code changes needed** - just set environment variables

✅ **Phone calling is optional** - WhatsApp still works without it

✅ **Easy to test** - use the test scripts provided

✅ **Production-ready** - environment variable approach works with any deployment platform
