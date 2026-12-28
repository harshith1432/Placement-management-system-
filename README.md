# Placement Management System

[![CI](https://github.com/harshith1432/Placement-management-system-/actions/workflows/ci.yml/badge.svg)](https://github.com/harshith1432/Placement-management-system-/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python](https://img.shields.io/badge/python-3.12-blue.svg)

A modern, secure, and professional application built to manage student placements and automate notifications via WhatsApp and Twilio.

## 🚀 Features

- **Real-time Notifications**: Automated WhatsApp messages and voice calls for placement updates.
- **Multilingual Support**: Intelligent translation of notification scripts into students' mother tongues.
- **Bulk Operations**: Upload and manage students via bulk Excel/CSV processing.
- **Secure Architecture**: Reorganized directory structure with sensitive information protected via environment variables.
- **Interactive Dashboard**: Modern UI for teachers and admins to track placement stats and manage queues.

## 📁 Project Structure

```text
Placement Management System/
├── .env.example          # Template for environment variables
├── .gitignore            # Git exclusion rules
├── app.py                # Main Flask entry point
├── instance/             # Database and local configurations
├── src/
    ├── python/           # Core backend logic (Twilio, WhatsApp, Translation)
    └── node/             # WhatsApp automation bot server
```

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js 18+
- Twilio Account (for voice calls)
- WhatsApp Account (for bot automation)

### Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/harshith1432/Placement-management-system-
   cd Placement-management-system-
   ```

2. **Backend Setup**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Node.js Bot Setup**:
   ```bash
   cd src/node
   npm install
   ```

4. **Environment Variables**:
   - Copy `.env.example` to `.env`.
   - Fill in your Twilio credentials and database URL.

### Running the Application
```bash
python app.py
```

## 📜 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
