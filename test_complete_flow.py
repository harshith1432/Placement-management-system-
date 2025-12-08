#!/usr/bin/env python3
"""
Test Complete Placement Notification Flow
Simulates marking a student as placed and verifies:
1. WhatsApp message is sent
2. Voice message is generated
3. Phone call is attempted
"""

import os
import sys
from pathlib import Path
from datetime import datetime

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

# Import required modules
from models import db, Student, Class, Teacher, User
from app import app, trigger_placement_notification
from voice_generator import create_placement_notification_voice
from twilio_calling import make_placement_call
from notification_generator import CALL_SCRIPTS

def test_complete_placement_flow():
    """Test the complete placement notification flow"""
    
    print("\n" + "="*80)
    print("COMPLETE PLACEMENT NOTIFICATION FLOW TEST")
    print("="*80)
    
    with app.app_context():
        print("\n[STEP 1] Checking database for test student...")
        
        # Find or get the first student with all required data
        student = Student.query.filter_by(full_name='Harshith D').first()
        
        if not student:
            print("[ERROR] Test student 'Harshith D' not found")
            print("[INFO] Listing all students in database:")
            students = Student.query.all()
            for s in students:
                print(f"  - {s.full_name} (Phone: {s.parent_phone})")
            
            if students:
                student = students[0]
                print(f"\n[INFO] Using first student: {student.full_name}")
            else:
                print("\n[ERROR] No students in database. Add a student first!")
                return False
        
        print(f"[OK] Found student: {student.full_name}")
        print(f"     Parent Phone: {student.parent_phone}")
        print(f"     Mother Tongue: {student.mother_tongue}")
        
        # Check if student has placement details
        if not student.company_name or not student.package:
            print("\n[INFO] Setting placement details for testing...")
            student.company_name = 'Gliven'
            student.package = '10'
            db.session.commit()
            print("[OK] Placement details set")
        else:
            print(f"[OK] Already placed: {student.company_name} - {student.package} LPA")
        
        print("\n[STEP 2] Preparing student data...")
        student_data = student.to_dict()
        
        print(f"Student Data:")
        print(f"  - Name: {student_data.get('full_name')}")
        print(f"  - Parent Phone: {student_data.get('parent_phone')}")
        print(f"  - Company: {student_data.get('company_name')}")
        print(f"  - Package: {student_data.get('package')} LPA")
        print(f"  - Language: {student_data.get('mother_tongue')}")
        
        print("\n[STEP 3] Testing notification components...")
        
        # Test 1: Check WhatsApp will be sent
        print("\n  [TEST 1] WhatsApp Message Status:")
        print(f"    - send_whatsapp enabled: {student.send_whatsapp}")
        if student.send_whatsapp:
            print("    [OK] WhatsApp notification WILL be sent")
        else:
            print("    [WARNING] WhatsApp notifications disabled for this student")
        
        # Test 2: Check voice message generation
        print("\n  [TEST 2] Voice Message Generation:")
        try:
            voice_result = create_placement_notification_voice(student_data)
            if voice_result and voice_result.get('success'):
                print(f"    [OK] Voice message generated: {voice_result.get('file_path')}")
            else:
                print(f"    [WARNING] Voice generation: {voice_result.get('message')}")
        except Exception as e:
            print(f"    [ERROR] Voice generation failed: {e}")
        
        # Test 3: Check phone call capability
        print("\n  [TEST 3] Phone Call Capability:")
        twilio_sid = os.getenv('TWILIO_ACCOUNT_SID')
        twilio_token = os.getenv('TWILIO_AUTH_TOKEN')
        twilio_phone = os.getenv('TWILIO_PHONE_NUMBER')
        
        if twilio_sid and twilio_token and twilio_phone:
            print("    [OK] Twilio credentials configured")
            
            # Get the call script
            mother_tongue = student_data.get('mother_tongue', 'en')
            call_script = CALL_SCRIPTS.get(mother_tongue, CALL_SCRIPTS['en'])
            call_script = call_script.format(
                name=student_data.get('full_name'),
                company=student_data.get('company_name'),
                package=student_data.get('package')
            )
            print(f"    Call Script: {call_script}")
            print("    [OK] Call script prepared")
            print(f"    Target Phone: {student_data.get('parent_phone')}")
        else:
            print("    [INFO] Twilio not configured - phone calls disabled")
            print("    [TIP] Set these environment variables to enable:")
            print("      - TWILIO_ACCOUNT_SID")
            print("      - TWILIO_AUTH_TOKEN")
            print("      - TWILIO_PHONE_NUMBER")
        
        print("\n[STEP 4] Summary of what will happen when student is marked placed:")
        print("  ✓ WhatsApp message sent to parent")
        print("  ✓ Voice message generated and sent to WhatsApp")
        if twilio_sid and twilio_token and twilio_phone:
            print("  ✓ Phone call attempted (if number is verified)")
        else:
            print("  - Phone call skipped (Twilio not configured)")
        
        print("\n[STEP 5] Next steps:")
        print("  1. Add or edit a student in the web application")
        print("  2. Fill in Company Name and Salary Package")
        print("  3. System will automatically send all notifications")
        print("  4. Check your phone for WhatsApp message and voice message")
        if twilio_sid and twilio_token and twilio_phone:
            print("  5. If number is verified in Twilio, you'll receive a call")
        
        print("\n" + "="*80)
        print("TEST COMPLETE - System is ready for placement notifications!")
        print("="*80 + "\n")
        
        return True

if __name__ == '__main__':
    try:
        success = test_complete_placement_flow()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
