#!/usr/bin/env python
"""
Test Twilio Configuration
Verify that Twilio credentials are properly set and accessible
"""

import os
import sys

def test_credentials():
    print("\n" + "=" * 70)
    print("TWILIO CONFIGURATION CHECK")
    print("=" * 70)
    
    TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
    TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
    
    print(f"\n✓ TWILIO_ACCOUNT_SID set: {bool(TWILIO_ACCOUNT_SID)}")
    if TWILIO_ACCOUNT_SID:
        print(f"  Value: {TWILIO_ACCOUNT_SID[:5]}...{TWILIO_ACCOUNT_SID[-5:]}")
    
    print(f"✓ TWILIO_AUTH_TOKEN set: {bool(TWILIO_AUTH_TOKEN)}")
    if TWILIO_AUTH_TOKEN:
        print(f"  Value: {TWILIO_AUTH_TOKEN[:5]}...{TWILIO_AUTH_TOKEN[-5:]}")
    
    print(f"✓ TWILIO_PHONE_NUMBER set: {bool(TWILIO_PHONE_NUMBER)}")
    if TWILIO_PHONE_NUMBER:
        print(f"  Value: {TWILIO_PHONE_NUMBER}")
    
    print("\n" + "=" * 70)
    
    if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_PHONE_NUMBER:
        print("✅ ALL TWILIO CREDENTIALS CONFIGURED\n")
        
        # Try to initialize Twilio
        try:
            from twilio.rest import Client
            print("📡 Attempting to connect to Twilio...")
            
            client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            account = client.api.accounts.get()
            
            print(f"\n✅ TWILIO CONNECTION SUCCESSFUL\n")
            print(f"Account SID: {account.sid}")
            print(f"Account Status: {account.status}")
            print(f"Account Friendly Name: {account.friendly_name}")
            print(f"Account Type: {account.type}")
            
            print("\n" + "=" * 70)
            print("✅ READY TO MAKE PHONE CALLS")
            print("=" * 70 + "\n")
            return True
            
        except ImportError:
            print("❌ ERROR: Twilio library not installed")
            print("   Run: pip install twilio")
            return False
        except Exception as e:
            print(f"❌ CONNECTION FAILED: {str(e)}")
            print("\nPossible issues:")
            print("  • Invalid Account SID")
            print("  • Invalid Auth Token")
            print("  • Network connection issue")
            print("  • Twilio account suspended")
            return False
    else:
        print("❌ MISSING TWILIO CREDENTIALS\n")
        missing = []
        if not TWILIO_ACCOUNT_SID:
            missing.append("TWILIO_ACCOUNT_SID")
        if not TWILIO_AUTH_TOKEN:
            missing.append("TWILIO_AUTH_TOKEN")
        if not TWILIO_PHONE_NUMBER:
            missing.append("TWILIO_PHONE_NUMBER")
        
        print(f"Missing: {', '.join(missing)}\n")
        print("Set them using (Windows PowerShell):")
        print("  $env:TWILIO_ACCOUNT_SID = 'AC540b9cbfaf9a78bc072dae71bd09db04'")
        print("  $env:TWILIO_AUTH_TOKEN = 'a2172b730128ef2f10c1279b721aae98'")
        print("  $env:TWILIO_PHONE_NUMBER = '+16592461614'")
        print("\nOr (Linux/Mac):")
        print("  export TWILIO_ACCOUNT_SID='AC540b9cbfaf9a78bc072dae71bd09db04'")
        print("  export TWILIO_AUTH_TOKEN='a2172b730128ef2f10c1279b721aae98'")
        print("  export TWILIO_PHONE_NUMBER='+16592461614'")
        
        print("\n" + "=" * 70 + "\n")
        return False

if __name__ == "__main__":
    success = test_credentials()
    sys.exit(0 if success else 1)
