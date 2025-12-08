"""
Twilio Integration Module
Handles phone call notifications using Twilio API
Only used for phone calls - does NOT affect WhatsApp messages
"""

import os
from datetime import datetime

# Twilio configuration
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')  # Your Twilio phone number

TWILIO_AVAILABLE = TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_PHONE_NUMBER

if TWILIO_AVAILABLE:
    try:
        from twilio.rest import Client
        TWILIO_CLIENT_AVAILABLE = True
    except ImportError:
        print("[WARNING] Twilio library not installed. Install with: pip install twilio")
        TWILIO_CLIENT_AVAILABLE = False
else:
    TWILIO_CLIENT_AVAILABLE = False

# Twilio client instance (lazily initialized)
_twilio_client = None


def get_twilio_client():
    """Get or initialize Twilio client"""
    global _twilio_client
    
    if not TWILIO_AVAILABLE:
        return None
    
    if not TWILIO_CLIENT_AVAILABLE:
        return None
    
    if _twilio_client is None:
        try:
            _twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            print("[TWILIO] Client initialized successfully")
        except Exception as e:
            print(f"[TWILIO] Failed to initialize client: {e}")
            return None
    
    return _twilio_client


def check_twilio_available():
    """
    Check if Twilio calling is available
    
    Returns:
        bool: True if Twilio is configured and available, False otherwise
    """
    if not TWILIO_AVAILABLE:
        print("[TWILIO] Credentials not found. Configure:")
        print("  export TWILIO_ACCOUNT_SID=your_account_sid")
        print("  export TWILIO_AUTH_TOKEN=your_auth_token")
        print("  export TWILIO_PHONE_NUMBER=your_twilio_phone_number")
        return False
    
    if not TWILIO_CLIENT_AVAILABLE:
        print("[TWILIO] Twilio library not available")
        return False
    
    return True


def make_call_with_script(parent_phone, call_script, student_name, company_name):
    """
    Make a phone call with the given script using Twilio
    
    Args:
        parent_phone (str): Parent's phone number (with country code, e.g., +918088915514)
        call_script (str): The script to be read during the call
        student_name (str): Student's name (for logging)
        company_name (str): Company name (for logging)
    
    Returns:
        dict: {
            'success': bool,
            'call_sid': str,
            'message': str,
            'error': str or None
        }
    """
    
    if not check_twilio_available():
        return {
            'success': False,
            'call_sid': None,
            'message': 'Twilio not configured',
            'error': 'Missing Twilio credentials'
        }
    
    try:
        # Format phone number
        if not parent_phone.startswith('+'):
            # Assume India number if no country code
            parent_phone = f'+91{parent_phone[-10:]}'
        
        # Get Twilio client
        client = get_twilio_client()
        if not client:
            return {
                'success': False,
                'call_sid': None,
                'message': 'Failed to initialize Twilio',
                'error': 'Client initialization failed'
            }
        
        print(f"\n[TWILIO] Initiating call to {parent_phone}")
        print(f"[TWILIO] Student: {student_name} | Company: {company_name}")
        print(f"[TWILIO] Script length: {len(call_script)} characters")
        
        # Create TwiML for the call (Interactive Voice Response)
        # This will play the message as an audio file or use text-to-speech
        twiml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say voice="alice" language="en-IN">
        {call_script}
    </Say>
    <Pause length="2"/>
    <Say voice="alice" language="en-IN">
        Thank you for listening. Goodbye.
    </Say>
</Response>"""
        
        # Make the call
        call = client.calls.create(
            to=parent_phone,
            from_=TWILIO_PHONE_NUMBER,
            twiml=twiml_response,
            timeout=30
        )
        
        print(f"[TWILIO] Call initiated successfully!")
        print(f"[TWILIO] Call SID: {call.sid}")
        print(f"[TWILIO] Status: {call.status}")
        
        return {
            'success': True,
            'call_sid': call.sid,
            'message': f'Call initiated. SID: {call.sid}',
            'error': None,
            'status': call.status,
            'timestamp': datetime.now().isoformat()
        }
        
    except Exception as e:
        error_msg = str(e)
        print(f"[TWILIO] Error making call: {error_msg}")
        
        return {
            'success': False,
            'call_sid': None,
            'message': 'Failed to make call',
            'error': error_msg,
            'timestamp': datetime.now().isoformat()
        }


def make_call_simple(parent_phone, call_script):
    """
    Simple wrapper for making calls
    
    Args:
        parent_phone (str): Parent's phone number
        call_script (str): Script to be read during the call
    
    Returns:
        dict: Call result
    """
    return make_call_with_script(parent_phone, call_script, 'Student', 'Company')


def make_placement_call(student_data):
    """
    Make a placement notification call using Twilio
    
    Args:
        student_data (dict): Student data dictionary containing:
            - full_name: Student's full name
            - parent_phone: Parent's phone number
            - company_name: Company name
            - package: Salary package
            - mother_tongue: Language code
    
    Returns:
        dict: {
            'success': bool,
            'message': str,
            'call_sid': str or None
        }
    """
    try:
        from notification_generator import CALL_SCRIPTS
        
        # Extract data
        student_name = student_data.get('full_name', 'Student')
        parent_phone = student_data.get('parent_phone', '').strip()
        company_name = student_data.get('company_name', 'Company')
        package = student_data.get('package', 'Unknown')
        mother_tongue = student_data.get('mother_tongue', 'en')
        
        # Validate phone number
        if not parent_phone:
            return {
                'success': False,
                'message': 'Parent phone number not found',
                'call_sid': None
            }
        
        # Get call script in the appropriate language
        call_script = CALL_SCRIPTS.get(mother_tongue, CALL_SCRIPTS['en'])
        call_script = call_script.format(
            name=student_name,
            company=company_name,
            package=package
        )
        
        print(f"\n{'='*60}")
        print(f"Making placement notification call")
        print(f"{'='*60}")
        print(f"Parent: {student_name}'s parent | Phone: {parent_phone}")
        print(f"Company: {company_name} | Package: {package} LPA")
        print(f"Language: {mother_tongue}")
        print(f"{'='*60}\n")
        
        # Make the call
        result = make_call_with_script(
            parent_phone=parent_phone,
            call_script=call_script,
            student_name=student_name,
            company_name=company_name
        )
        
        return result
        
    except Exception as e:
        print(f"[ERROR] Error making placement call: {e}")
        return {
            'success': False,
            'message': str(e),
            'call_sid': None
        }


def test_twilio_config():
    """Test Twilio configuration"""
    
    print("\n" + "="*80)
    print("TWILIO CONFIGURATION TEST")
    print("="*80)
    
    print(f"\n[CONFIG] Account SID: {TWILIO_ACCOUNT_SID[:10] + '...' if TWILIO_ACCOUNT_SID else 'NOT SET'}")
    print(f"[CONFIG] Auth Token: {'SET' if TWILIO_AUTH_TOKEN else 'NOT SET'}")
    print(f"[CONFIG] Phone Number: {TWILIO_PHONE_NUMBER if TWILIO_PHONE_NUMBER else 'NOT SET'}")
    
    print(f"\n[CHECK] Twilio Available: {check_twilio_available()}")
    print(f"[CHECK] Client Available: {TWILIO_CLIENT_AVAILABLE}")
    
    if check_twilio_available():
        client = get_twilio_client()
        if client:
            print("[OK] Twilio client initialized successfully")
            print("[OK] Ready to make calls")
        else:
            print("[ERROR] Failed to initialize Twilio client")
    else:
        print("[INFO] Twilio not configured - calling disabled")
        print("[INFO] To enable, set these environment variables:")
        print("      TWILIO_ACCOUNT_SID")
        print("      TWILIO_AUTH_TOKEN")
        print("      TWILIO_PHONE_NUMBER")
    
    print("\n" + "="*80 + "\n")


if __name__ == '__main__':
    test_twilio_config()
