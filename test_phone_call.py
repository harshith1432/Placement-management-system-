#!/usr/bin/env python3
"""
Test Phone Call Feature for Placement Notifications
Tests if Twilio phone calling works with the updated system
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

def test_twilio_credentials():
    """Test if Twilio credentials are set"""
    print("\n" + "="*70)
    print("TWILIO CREDENTIALS CHECK")
    print("="*70)
    
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    phone = os.getenv('TWILIO_PHONE_NUMBER')
    
    checks = {
        'TWILIO_ACCOUNT_SID': account_sid,
        'TWILIO_AUTH_TOKEN': auth_token,
        'TWILIO_PHONE_NUMBER': phone
    }
    
    all_set = True
    for key, value in checks.items():
        if value:
            print(f"[OK] {key}: {value[:10]}...") if len(str(value)) > 10 else print(f"[OK] {key}: {value}")
        else:
            print(f"[MISSING] {key}: Not set")
            all_set = False
    
    print("="*70)
    return all_set

def test_placement_call():
    """Test the phone call function"""
    from twilio_calling import make_placement_call
    
    print("\n" + "="*70)
    print("TESTING PLACEMENT CALL FUNCTION")
    print("="*70)
    
    # Sample student data
    student_data = {
        'full_name': 'Harshith D',
        'parent_phone': '8088915514',  # Your test number
        'company_name': 'Gliven',
        'package': '10',
        'mother_tongue': 'en'
    }
    
    print("\nTest Data:")
    print(f"  Student: {student_data['full_name']}")
    print(f"  Parent Phone: {student_data['parent_phone']}")
    print(f"  Company: {student_data['company_name']}")
    print(f"  Package: {student_data['package']} LPA")
    print(f"  Language: {student_data['mother_tongue']}")
    
    print("\nAttempting to make phone call...")
    print("-" * 70)
    
    result = make_placement_call(student_data)
    
    print("-" * 70)
    print("\nRESULT:")
    print(f"  Success: {result.get('success')}")
    print(f"  Message: {result.get('message')}")
    
    if result.get('success'):
        print(f"  Call SID: {result.get('call_sid')}")
        print(f"  Status: {result.get('status', 'N/A')}")
        print("\n[SUCCESS] Phone call initiated successfully!")
        print("[INFO] Check your phone for the call...")
    else:
        print(f"  Error: {result.get('error', 'Unknown error')}")
        print("\n[FAILED] Could not make phone call")
        if 'missing' in result.get('message', '').lower():
            print("[TIP] Make sure TWILIO_ACCOUNT_SID is set correctly")
    
    print("="*70 + "\n")
    return result.get('success', False)

def main():
    """Main test function"""
    print("\n")
    print("*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + "  PLACEMENT MANAGEMENT SYSTEM - PHONE CALL TEST".center(68) + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    
    # Step 1: Check credentials
    if not test_twilio_credentials():
        print("\n[ERROR] Twilio credentials not set!")
        print("\nTo enable phone calling, set environment variables:")
        print("  $env:TWILIO_ACCOUNT_SID = 'your_account_sid'")
        print("  $env:TWILIO_AUTH_TOKEN = 'your_auth_token'")
        print("  $env:TWILIO_PHONE_NUMBER = 'your_twilio_phone'")
        return False
    
    # Step 2: Test phone call
    try:
        success = test_placement_call()
        return success
    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
