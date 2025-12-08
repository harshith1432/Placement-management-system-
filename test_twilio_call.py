#!/usr/bin/env python
"""
Test Twilio Phone Calling
Make a test call to verify Twilio integration is working
"""

import os
import sys
from datetime import datetime

def test_twilio_call():
    print("\n" + "=" * 70)
    print("TWILIO PHONE CALL TEST")
    print("=" * 70)
    
    # Get credentials
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    from_number = os.getenv('TWILIO_PHONE_NUMBER')
    
    if not all([account_sid, auth_token, from_number]):
        print("\n❌ Missing Twilio credentials")
        print("\nSet them using:")
        print("  $env:TWILIO_ACCOUNT_SID = 'AC540b9cbfaf9a78bc072dae71bd09db04'")
        print("  $env:TWILIO_AUTH_TOKEN = 'a2172b730128ef2f10c1279b721aae98'")
        print("  $env:TWILIO_PHONE_NUMBER = '+16592461614'")
        return False
    
    try:
        from twilio.rest import Client
        from twilio.twiml.voice_response import VoiceResponse
    except ImportError:
        print("\n❌ Twilio library not installed")
        print("Run: pip install twilio")
        return False
    
    try:
        # Initialize client
        print(f"\n📡 Initializing Twilio client...")
        client = Client(account_sid, auth_token)
        print(f"✅ Twilio client initialized")
        print(f"   From Number: {from_number}")
        
        # TEST PHONE NUMBER - CHANGE THIS TO YOUR PHONE
        TO_NUMBER = "+918088915514"  # ⚠️ CHANGE THIS TO YOUR PHONE NUMBER
        
        print(f"\n📞 PHONE CALL TEST")
        print(f"   To Number: {TO_NUMBER}")
        print(f"   From Number: {from_number}")
        print(f"   Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Create voice response
        print(f"\n🎤 Creating voice message...")
        response = VoiceResponse()
        response.say(
            "Hello! This is a test call from the Placement Management System. "
            "If you receive this message, Twilio calling is working correctly. "
            "Thank you!",
            voice="alice"
        )
        response.hangup()
        
        print(f"✅ Voice message created")
        
        # Make the call
        print(f"\n📞 Initiating phone call...")
        call = client.calls.create(
            to=TO_NUMBER,
            from_=from_number,
            twiml=response.to_xml()
        )
        
        print(f"\n✅ CALL INITIATED SUCCESSFULLY\n")
        print(f"   Call SID: {call.sid}")
        print(f"   Status: {call.status}")
        print(f"   Direction: {call.direction}")
        print(f"   Created: {call.date_created}")
        print(f"   From: {call.from_}")
        print(f"   To: {call.to}")
        
        print(f"\n💡 Your phone will ring in ~5-10 seconds")
        print(f"   Expected: Automated voice message in English")
        print(f"   Action: Answer the call to hear the message")
        
        print("\n" + "=" * 70)
        print("✅ PHONE CALLING IS WORKING")
        print("=" * 70 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        print(f"\nPossible issues:")
        print(f"   • Invalid account credentials")
        print(f"   • Phone number format incorrect (use +country_code number)")
        print(f"   • Twilio trial account - need to verify phone number")
        print(f"   • Insufficient account credit")
        print(f"   • Twilio account suspended or in trial mode")
        print(f"\nNote: Phone numbers on trial accounts must be verified in Twilio console")
        
        print("\n" + "=" * 70 + "\n")
        return False

def main():
    print("\n" + "=" * 70)
    print("TWILIO CALL TEST SETUP")
    print("=" * 70)
    
    to_number = input("\n📱 Enter phone number to call (or press Enter for +918088915514): ").strip()
    
    if not to_number:
        print("Using default: +918088915514")
    else:
        # Override the default number
        import subprocess
        globals()['TO_NUMBER'] = to_number
    
    print("\n⚠️  IMPORTANT NOTES:")
    print("   • You must verify your phone number in Twilio console")
    print("   • Trial accounts can only call verified numbers")
    print("   • Calls may take 10-30 seconds to connect")
    print("   • A charge may apply depending on your plan")
    
    confirm = input("\nProceed with test call? (yes/no): ").strip().lower()
    
    if confirm != 'yes':
        print("Test cancelled.")
        return False
    
    return test_twilio_call()

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
