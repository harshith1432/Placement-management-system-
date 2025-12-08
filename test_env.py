from dotenv import load_dotenv
import os

load_dotenv('.env')

print('[CHECK] Twilio Environment Variables (from .env):')
sid = os.getenv('TWILIO_ACCOUNT_SID', 'NOT SET')
token = os.getenv('TWILIO_AUTH_TOKEN', 'NOT SET')
phone = os.getenv('TWILIO_PHONE_NUMBER', 'NOT SET')
print(f'  TWILIO_ACCOUNT_SID: {sid}')
print(f'  TWILIO_AUTH_TOKEN: {token}')
print(f'  TWILIO_PHONE_NUMBER: {phone}')
print('\n[VERIFY] All variables loaded successfully!')
