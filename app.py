"""
Placement Management System - Flask Application
Complete web application for managing placements with Admin and Teacher roles
"""
import os
import secrets
import atexit
import subprocess
import time
from datetime import datetime
from functools import wraps
from pathlib import Path

# Load environment variables from .env file if it exists
from dotenv import load_dotenv
env_path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(env_path):
    load_dotenv(env_path)

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_session import Session
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash

from models import db, User, Teacher, Class, Student, UserSession
from voice_generator import create_placement_notification_voice
from whatsapp_automation import send_placement_whatsapp, initialize_whatsapp
from twilio_calling import make_placement_call


# ==================== Node.js Bot Process Management ====================

class NodeBotManager:
    """Manages the Node.js WhatsApp bot process lifecycle"""
    
    def __init__(self):
        self.bot_process = None
        self.bot_running = False
        self.is_dev_mode = False
    
    def start_bot(self, debug_mode=False):
        """
        Start the Node.js bot process in the background.
        
        Args:
            debug_mode (bool): If True, show bot output; if False, run silently
        
        Returns:
            bool: True if bot started successfully, False otherwise
        """
        try:
            # Don't start multiple instances
            if self.bot_running and self.bot_process and self.bot_process.poll() is None:
                print("[BOT] ℹ[*]  Node.js bot is already running (PID: {})".format(self.bot_process.pid))
                return True
            
            # Get project directory
            project_dir = os.path.dirname(os.path.abspath(__file__))
            bot_script = os.path.join(project_dir, 'index.js')
            
            # Check if index.js exists
            if not os.path.exists(bot_script):
                print("[BOT] [*] Error: index.js not found at {}".format(bot_script))
                self.bot_running = False
                return False
            
            # Prepare startup info (for Windows)
            startup_info = None
            if os.name == 'nt':  # Windows
                startup_info = subprocess.STARTUPINFO()
                startup_info.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                startup_info.wShowWindow = subprocess.SW_HIDE
            
            # IMPORTANT: Show bot output so QR code is visible
            # Always show stdout/stderr for bot initialization
            stdout = None  # Inherit parent's stdout to show QR code
            stderr = None  # Inherit parent's stderr to show errors
            
            # Start the Node.js bot process
            self.bot_process = subprocess.Popen(
                ['node', 'index.js'],
                cwd=project_dir,
                stdout=stdout,
                stderr=stderr,
                startupinfo=startup_info,
                creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == 'nt' else 0
            )
            
            self.bot_running = True
            print("[BOT] [*] Node.js bot started successfully (PID: {})".format(self.bot_process.pid))
            print("[BOT] [*] Watch above for WhatsApp QR code...")
            
            # Give bot more time to initialize (increased to 10 seconds for Chrome startup)
            print("[BOT] [*] Waiting for bot initialization (up to 15 seconds)...")
            for i in range(15):
                time.sleep(1)
                if self.bot_process.poll() is not None:
                    # Process exited
                    break
                if (i + 1) % 5 == 0:
                    print("[BOT] [*] Still initializing... ({} seconds elapsed)".format(i + 1))
            
            # Check if process is still alive
            if self.bot_process.poll() is not None:
                print("[BOT] [*][*]  Bot process exited immediately. Check index.js for errors.")
                print("[BOT] [*] Possible causes:")
                print("[BOT]    - Port 3000 already in use")
                print("[BOT]    - Missing npm dependencies: run 'npm install'")
                print("[BOT]    - Node.js not installed or not in PATH")
                print("[BOT]    - Chrome/Chromium not installed or not accessible")
                self.bot_running = False
                return False
            
            return True
        
        except FileNotFoundError as e:
            print("[BOT] [*] Error: Node.js not found. Make sure Node.js is installed and in PATH")
            print("[BOT] Details: {}".format(str(e)))
            self.bot_running = False
            return False
        
        except Exception as e:
            print("[BOT] [*] Error starting bot: {}".format(str(e)))
            self.bot_running = False
            return False
    
    def stop_bot(self):
        """
        Stop the Node.js bot process gracefully.
        
        Returns:
            bool: True if bot stopped, False if error
        """
        try:
            if not self.bot_process or not self.bot_running:
                return True
            
            # Check if process is still running
            if self.bot_process.poll() is not None:
                print("[BOT] ℹ[*]  Bot process already terminated")
                self.bot_running = False
                return True
            
            pid = self.bot_process.pid
            
            # Try graceful termination first
            print("[BOT] [*] Stopping bot process (PID: {})...".format(pid))
            
            if os.name == 'nt':  # Windows
                # Use Windows-specific process termination
                import subprocess as sp
                sp.Popen(['taskkill', '/F', '/PID', str(pid)], 
                        stdout=sp.PIPE, stderr=sp.PIPE)
            else:  # Unix/Linux/Mac
                # Use process group termination for Unix systems
                try:
                    os.killpg(os.getpgid(pid), 9)
                except (ProcessLookupError, OSError):
                    self.bot_process.kill()
            
            # Wait for process to terminate
            try:
                self.bot_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                # Force kill if graceful termination failed
                self.bot_process.kill()
                try:
                    self.bot_process.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    pass
            
            self.bot_running = False
            print("[BOT] [*] Bot process terminated successfully")
            return True
        
        except Exception as e:
            print("[BOT] [*][*]  Error stopping bot: {}".format(str(e)))
            self.bot_running = False
            return False
    
    def get_status(self):
        """Get the current status of the bot process"""
        if not self.bot_process or not self.bot_running:
            return {'status': 'stopped', 'pid': None}
        
        if self.bot_process.poll() is None:
            return {'status': 'running', 'pid': self.bot_process.pid}
        else:
            self.bot_running = False
            return {'status': 'crashed', 'pid': self.bot_process.pid}


# Create global bot manager instance
bot_manager = NodeBotManager()


def cleanup_bot_process():
    """Called when Flask exits to clean up bot process"""
    print("\n[SHUTDOWN] Cleaning up bot process...")
    bot_manager.stop_bot()
    print("[SHUTDOWN] [OK] Cleanup complete")


# Register atexit handler to clean up bot on shutdown
atexit.register(cleanup_bot_process)


# Configuration
UPLOAD_FOLDER = 'static/uploads'
AUDIO_FOLDER = 'static/audio'
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'jpg', 'jpeg', 'png'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# Initialize Flask app
app = Flask(__name__, instance_relative_config=True)

# Ensure instance folder exists
try:
    os.makedirs(app.instance_path, exist_ok=True)
except OSError:
    pass

# Use persistent secret key for multiple users
secret_key_file = os.path.join(app.instance_path, 'secret_key.txt')
if os.path.exists(secret_key_file):
    with open(secret_key_file, 'r') as f:
        app.config['SECRET_KEY'] = f.read().strip()
else:
    app.config['SECRET_KEY'] = secrets.token_hex(32)
    with open(secret_key_file, 'w') as f:
        f.write(app.config['SECRET_KEY'])

# Session configuration for multiple concurrent users
app.config['SESSION_TYPE'] = 'filesystem'
app.config['PERMANENT_SESSION_LIFETIME'] = 86400  # 24 hours
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SECURE'] = False  # Set to True if using HTTPS
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_NAME'] = 'placement_session'
app.config['SESSION_REFRESH_EACH_REQUEST'] = False

app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(app.instance_path, "database.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create upload folders
Path(UPLOAD_FOLDER).mkdir(parents=True, exist_ok=True)
Path(AUDIO_FOLDER).mkdir(parents=True, exist_ok=True)

# Configure session storage directory
app.config['SESSION_FILE_DIR'] = os.path.join(app.instance_path, 'flask_session')
Path(app.config['SESSION_FILE_DIR']).mkdir(parents=True, exist_ok=True)

# Initialize database
db.init_app(app)

# Initialize session for multiple concurrent users
session_obj = Session()
session_obj.init_app(app)


# ==================== Database Initialization ====================

def clear_old_sessions():
    """Clear all session files on application startup to force re-login"""
    session_dir = app.config.get('SESSION_FILE_DIR')
    if session_dir and os.path.exists(session_dir):
        try:
            for filename in os.listdir(session_dir):
                file_path = os.path.join(session_dir, filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)
            print("[SESSION] [*] Old sessions cleared - Users must login again")
        except Exception as e:
            print("[SESSION] [*][*]  Error clearing sessions: {}".format(str(e)))


def init_db():
    """Initialize the database with all tables and default admin"""
    with app.app_context():
        db.create_all()
        create_default_admin()


# ==================== Helper Functions ====================

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def admin_login_required(f):
    """Decorator to require admin login - checks admin_id session variable only"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session or not session.get('admin_id'):
            flash('Admin login required.', 'warning')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function


def teacher_login_required(f):
    """Decorator to require teacher login - checks teacher_id session variable only"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'teacher_id' not in session or not session.get('teacher_id'):
            flash('Teacher login required.', 'warning')
            return redirect(url_for('teacher_login'))
        return f(*args, **kwargs)
    return decorated_function


def login_required(f):
    """Generic login decorator - checks for either admin or teacher session"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session and 'teacher_id' not in session:
            flash('Please login first.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """Decorator to require admin role - uses admin_id session variable only"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session or not session.get('admin_id'):
            flash('Admin access required.', 'danger')
            return redirect(url_for('admin_login'))
        admin_user = db.session.get(User, session.get('admin_id'))
        if not admin_user or admin_user.role != 'admin':
            session.pop('admin_id', None)
            flash('Admin account no longer valid.', 'danger')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function


def teacher_required(f):
    """Decorator to require teacher role - uses teacher_id session variable only"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'teacher_id' not in session or not session.get('teacher_id'):
            flash('Teacher access required.', 'danger')
            return redirect(url_for('teacher_login'))
        teacher_user = db.session.get(User, session.get('teacher_id'))
        if not teacher_user or teacher_user.role != 'teacher':
            session.pop('teacher_id', None)
            flash('Teacher account no longer valid.', 'danger')
            return redirect(url_for('teacher_login'))
        return f(*args, **kwargs)
    return decorated_function


def create_default_admin():
    """Create default admin user if not exists"""
    admin = User.query.filter_by(username='admin', role='admin').first()
    if not admin:
        admin = User(username='admin', role='admin')
        admin.set_password('admin')
        db.session.add(admin)
        db.session.commit()
        print("[INFO] Default admin user created: admin/admin")


def trigger_placement_notification(student):
    """
    Trigger placement notification when company name and package are filled
    Sends: WhatsApp message + Voice message + Phone call (if Twilio configured)
    Respects student's send_whatsapp preference
    """
    try:
        if not student.company_name or not student.package:
            return False
        
        if student.notification_sent:
            return False  # Already sent
        
        # Check if student wants WhatsApp notifications
        if not student.send_whatsapp:
            print(f"[INFO] WhatsApp notifications disabled for student: {student.full_name}")
            return False
        
        student_data = student.to_dict()
        
        # Send WhatsApp notification
        whatsapp_result = send_placement_whatsapp(student_data)
        
        # Attempt to make phone call if Twilio is configured
        call_result = None
        try:
            call_result = make_placement_call(student_data)
            if call_result.get('success'):
                print(f"[CALL] [*] Phone call initiated: {call_result.get('call_sid')}")
            else:
                print(f"[CALL] ℹ[*]  Phone call not sent: {call_result.get('message')}")
        except Exception as e:
            print(f"[CALL] ℹ[*]  Phone calling skipped: {e}")
        
        # Update notification status
        if whatsapp_result:
            student.notification_sent = True
            student.notification_sent_at = datetime.utcnow()
            db.session.commit()
            return True
        
        return False
        
    except Exception as e:
        print(f"Error triggering placement notification: {e}")
        return False


# ==================== Application Context ====================

@app.before_request
def before_request():
    """Initialize database tables and create default admin"""
    db.create_all()
    create_default_admin()


# ==================== Authentication Routes ====================

@app.route('/login')
def login():
    """Main login page - redirect to admin or teacher login"""
    return render_template('login_choice.html')


@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login - stores only admin_id in session, preserves teacher_id"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        user = User.query.filter_by(username=username, role='admin').first()
        
        if user and user.check_password(password) and user.is_active:
            # Store ONLY admin_id - never clear teacher_id
            session.permanent = True
            session['admin_id'] = user.id
            session['admin_username'] = user.username
            
            flash(f'Welcome Admin {username}!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid admin credentials.', 'danger')
    
    return render_template('admin_login.html')


@app.route('/teacher/login', methods=['GET', 'POST'])
def teacher_login():
    """Teacher login - stores only teacher_id in session, preserves admin_id"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        user = User.query.filter_by(username=username, role='teacher').first()
        
        if user and user.check_password(password) and user.is_active:
            # Store ONLY teacher_id - never clear admin_id
            session.permanent = True
            session['teacher_id'] = user.id
            session['teacher_username'] = user.username
            
            flash(f'Welcome Teacher {username}!', 'success')
            return redirect(url_for('teacher_dashboard'))
        else:
            flash('Invalid teacher credentials.', 'danger')
    
    return render_template('teacher_login.html')


@app.route('/admin/logout')
@admin_required
def admin_logout():
    """Logout from admin session ONLY - does NOT clear teacher session"""
    username = session.pop('admin_id', None)
    session.pop('admin_username', None)
    flash('Admin logged out successfully.', 'info')
    # Redirect to home, which will show teacher dashboard if teacher is logged in
    return redirect(url_for('index'))


@app.route('/teacher/logout')
@teacher_required
def teacher_logout():
    """Logout from teacher session ONLY - does NOT clear admin session"""
    username = session.pop('teacher_id', None)
    session.pop('teacher_username', None)
    flash('Teacher logged out successfully.', 'info')
    # Redirect to home, which will show admin dashboard if admin is logged in
    return redirect(url_for('index'))


@app.route('/logout')
def logout():
    """Logout from both sessions"""
    session.pop('admin_id', None)
    session.pop('admin_username', None)
    session.pop('teacher_id', None)
    session.pop('teacher_username', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))



# ==================== Dashboard Routes ====================

@app.route('/')
def index():
    """Home page - redirect to appropriate dashboard based on session"""
    # Check admin session first
    if 'admin_id' in session and session.get('admin_id'):
        return redirect(url_for('admin_dashboard'))
    # Check teacher session
    if 'teacher_id' in session and session.get('teacher_id'):
        return redirect(url_for('teacher_dashboard'))
    # Neither logged in, go to login
    return redirect(url_for('login'))


@app.route('/dashboard')
def dashboard():
    """Generic dashboard - redirect to appropriate dashboard"""
    if 'admin_id' in session and session.get('admin_id'):
        return redirect(url_for('admin_dashboard'))
    if 'teacher_id' in session and session.get('teacher_id'):
        return redirect(url_for('teacher_dashboard'))
    return redirect(url_for('login'))


@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    """Admin dashboard - checks admin_id session variable ONLY"""
    # Get admin user from session
    admin_user = db.session.get(User, session.get('admin_id'))
    
    # Get search queries
    search_teacher = request.args.get('search_teacher', '').strip()
    search_class = request.args.get('search_class', '').strip()
    search_student = request.args.get('search_student', '').strip()
    
    teachers = Teacher.query.all()
    classes = Class.query.all()
    students = Student.query.all()
    
    # Filter teachers
    if search_teacher:
        teachers = [t for t in teachers if 
                   search_teacher.lower() in t.user.username.lower() or
                   search_teacher.lower() in t.full_name.lower() or
                   search_teacher.lower() in (t.email or '').lower()]
    
    # Filter classes
    if search_class:
        classes = [c for c in classes if 
                  search_class.lower() in c.course.lower() or
                  search_class.lower() in c.specialisation.lower()]
    
    # Filter students
    if search_student:
        students = [s for s in students if 
                   search_student.lower() in s.usn.lower() or
                   search_student.lower() in s.full_name.lower()]
    
    context = {
        'teachers_count': len(teachers),
        'classes_count': len(classes),
        'students_count': len(students),
        'placed_count': len([s for s in students if s.company_name]),
        'teachers': teachers,
        'classes': classes,
        'students': students,
        'search_teacher': search_teacher,
        'search_class': search_class,
        'search_student': search_student,
    }
    
    return render_template('admin_dashboard.html', **context)


@app.route('/teacher/dashboard')
@teacher_required
def teacher_dashboard():
    """Teacher dashboard - checks teacher_id session variable ONLY"""
    # Get teacher user from session
    teacher_user = db.session.get(User, session.get('teacher_id'))
    teacher = Teacher.query.filter_by(user_id=teacher_user.id).first()
    
    if not teacher:
        flash('Teacher profile not found.', 'danger')
        return redirect(url_for('teacher_logout'))
    
    # Get search query
    search_query = request.args.get('search', '').strip()
    
    # Show ALL classes to all teachers
    classes = Class.query.all()
    
    # Filter classes if search query provided (by course, specialisation, or teacher name)
    if search_query:
        classes = [cls for cls in classes if 
                  search_query.lower() in cls.course.lower() or 
                  search_query.lower() in cls.specialisation.lower() or
                  search_query.lower() in (cls.teacher.full_name.lower() if cls.teacher else '')]
    
    context = {
        'teacher': teacher,
        'classes': classes,
        'classes_count': len(classes),
        'students_count': sum([len(cls.students) for cls in classes]),
        'search_query': search_query,
    }
    
    return render_template('teacher_dashboard.html', **context)


# ==================== Admin - Teacher Management ====================

@app.route('/admin/teachers/add', methods=['GET', 'POST'])
@admin_required
def add_teacher():
    """Admin: Add new teacher account"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        full_name = request.form.get('full_name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        department = request.form.get('department', '').strip()
        
        # Validation
        if not username or not password:
            flash('Username and password are required.', 'danger')
            return redirect(url_for('add_teacher'))
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists.', 'danger')
            return redirect(url_for('add_teacher'))
        
        try:
            # Create user
            user = User(username=username, role='teacher')
            user.set_password(password)
            db.session.add(user)
            db.session.flush()
            
            # Create teacher profile
            teacher = Teacher(
                user_id=user.id,
                full_name=full_name,
                email=email,
                phone=phone,
                department=department
            )
            db.session.add(teacher)
            db.session.commit()
            
            flash(f'Teacher account created successfully: {username}', 'success')
            return redirect(url_for('admin_dashboard'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error creating teacher: {str(e)}', 'danger')
    
    return render_template('add_teacher.html')


@app.route('/admin/teachers')
@admin_required
def view_teachers():
    """Admin: View all teachers"""
    teachers = Teacher.query.all()
    return render_template('view_teachers.html', teachers=teachers)


@app.route('/admin/teacher/<int:teacher_id>')
@admin_required
def view_teacher(teacher_id):
    """Admin: View teacher details"""
    teacher = Teacher.query.get_or_404(teacher_id)
    classes = teacher.classes
    total_students = sum(len(list(cls.students)) for cls in classes) if classes else 0
    
    context = {
        'teacher': teacher,
        'classes': classes,
        'total_students': total_students,
    }
    
    return render_template('view_teacher.html', **context)


@app.route('/admin/teacher/<int:teacher_id>/edit', methods=['GET', 'POST'])
@admin_required
def edit_teacher(teacher_id):
    """Admin: Edit teacher details"""
    teacher = Teacher.query.get_or_404(teacher_id)
    
    if request.method == 'POST':
        teacher.full_name = request.form.get('full_name', '').strip()
        teacher.email = request.form.get('email', '').strip()
        teacher.phone = request.form.get('phone', '').strip()
        teacher.department = request.form.get('department', '').strip()
        
        try:
            db.session.commit()
            flash('Teacher updated successfully.', 'success')
            return redirect(url_for('view_teacher', teacher_id=teacher.id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating teacher: {str(e)}', 'danger')
    
    return render_template('edit_teacher.html', teacher=teacher)


@app.route('/admin/teacher/<int:teacher_id>/delete', methods=['POST'])
@admin_required
def delete_teacher(teacher_id):
    """Admin: Delete teacher"""
    teacher = Teacher.query.get_or_404(teacher_id)
    user_id = teacher.user_id
    
    try:
        db.session.delete(teacher)
        user = db.session.get(User, user_id)
        if user:
            db.session.delete(user)
        db.session.commit()
        flash('Teacher deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting teacher: {str(e)}', 'danger')
    
    return redirect(url_for('view_teachers'))


# ==================== Class Management ====================

@app.route('/teacher/class/add', methods=['GET', 'POST'])
@teacher_required
def add_class():
    """Teacher: Add new class"""
    if request.method == 'POST':
        course = request.form.get('course', '').strip()
        specialisation = request.form.get('specialisation', '').strip()
        
        if not course or not specialisation:
            flash('Course and specialisation are required.', 'danger')
            return redirect(url_for('add_class'))
        
        # Check if class already exists (same course + specialisation)
        existing_class = Class.query.filter_by(
            course=course,
            specialisation=specialisation
        ).first()
        
        if existing_class:
            flash(f'Class "{course} - {specialisation}" already exists! Created by {existing_class.teacher.full_name if existing_class.teacher else "Unknown"}', 'warning')
            return redirect(url_for('teacher_dashboard'))
        
        try:
            # Get teacher from session (teacher_id is set when teacher logs in)
            teacher = Teacher.query.filter_by(user_id=session['teacher_id']).first()
            
            if not teacher:
                flash('Teacher profile not found.', 'danger')
                return redirect(url_for('teacher_dashboard'))
            
            class_obj = Class(
                teacher_id=teacher.id,
                course=course,
                specialisation=specialisation
            )
            db.session.add(class_obj)
            db.session.commit()
            
            flash('Class added successfully.', 'success')
            return redirect(url_for('teacher_dashboard'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding class: {str(e)}', 'danger')
    
    return render_template('add_class.html')


@app.route('/class/<int:class_id>/dashboard')
@login_required
def class_dashboard(class_id):
    """Class dashboard - view and manage students"""
    class_obj = Class.query.get_or_404(class_id)
    students = list(class_obj.students)
    
    # Get search query
    search_query = request.args.get('search', '').strip()
    
    # Filter students if search query provided (by USN or name)
    if search_query:
        students = [s for s in students if 
                   search_query.lower() in s.usn.lower() or
                   search_query.lower() in s.full_name.lower()]
        
        # Remove duplicates while preserving order
        seen_usn = set()
        unique_students = []
        for student in students:
            if student.usn not in seen_usn:
                unique_students.append(student)
                seen_usn.add(student.usn)
        students = unique_students
    else:
        # Remove duplicates from all students too (safety check)
        seen_usn = set()
        unique_students = []
        for student in students:
            if student.usn not in seen_usn:
                unique_students.append(student)
                seen_usn.add(student.usn)
        students = unique_students
    
    context = {
        'class': class_obj,
        'students': students,
        'students_count': len(students),
        'placed_count': len([s for s in students if s.company_name]),
        'search_query': search_query,
    }
    
    return render_template('class_dashboard.html', **context)


@app.route('/class/<int:class_id>/edit', methods=['GET', 'POST'])
@teacher_required
def edit_class(class_id):
    """Teacher/Admin: Edit class"""
    class_obj = Class.query.get_or_404(class_id)
    
    if request.method == 'POST':
        class_obj.course = request.form.get('course', '').strip()
        class_obj.specialisation = request.form.get('specialisation', '').strip()
        
        try:
            db.session.commit()
            flash('Class updated successfully.', 'success')
            return redirect(url_for('class_dashboard', class_id=class_obj.id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating class: {str(e)}', 'danger')
    
    return render_template('edit_class.html', class_obj=class_obj)


@app.route('/class/<int:class_id>/delete', methods=['POST'])
@teacher_required
def delete_class(class_id):
    """Teacher: Delete class"""
    class_obj = Class.query.get_or_404(class_id)
    
    try:
        db.session.delete(class_obj)
        db.session.commit()
        flash('Class deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting class: {str(e)}', 'danger')
    
    return redirect(url_for('teacher_dashboard'))


# ==================== Student Management ====================

@app.route('/class/<int:class_id>/student/add', methods=['GET', 'POST'])
@login_required
def add_student(class_id):
    """Add new student to class"""
    class_obj = Class.query.get_or_404(class_id)
    
    if request.method == 'POST':
        # Get form data
        usn = request.form.get('usn', '').strip().upper()
        full_name = request.form.get('full_name', '').strip()
        phone_number = request.form.get('phone_number', '').strip()
        email_id = request.form.get('email_id', '').strip()
        mother_tongue = request.form.get('mother_tongue', '').strip()
        parent_name = request.form.get('parent_name', '').strip()
        parent_phone = request.form.get('parent_phone', '').strip()
        parent_email = request.form.get('parent_email', '').strip()
        company_name = request.form.get('company_name', '').strip() or None
        package = request.form.get('package', '').strip() or None
        send_whatsapp = request.form.get('send_whatsapp') == '1'
        
        # Validation
        if not all([usn, full_name, phone_number, email_id, parent_name, parent_phone, parent_email]):
            flash('All required fields must be filled.', 'danger')
            return redirect(url_for('add_student', class_id=class_id))
        
        # Check for duplicate USN
        if Student.query.filter_by(usn=usn).first():
            flash('USN already exists.', 'danger')
            return redirect(url_for('add_student', class_id=class_id))
        
        try:
            student = Student(
                class_id=class_id,
                usn=usn,
                full_name=full_name,
                phone_number=phone_number,
                email_id=email_id,
                mother_tongue=mother_tongue,
                parent_name=parent_name,
                parent_phone=parent_phone,
                parent_email=parent_email,
                company_name=company_name,
                package=package,
                send_whatsapp=send_whatsapp
            )
            
            # Handle file upload
            if 'confirmation_letter' in request.files:
                file = request.files['confirmation_letter']
                if file and file.filename and allowed_file(file.filename):
                    filename = secure_filename(f"{usn}_{file.filename}")
                    filepath = os.path.join(UPLOAD_FOLDER, filename)
                    file.save(filepath)
                    student.confirmation_letter_path = filepath
            
            db.session.add(student)
            db.session.commit()
            
            # Trigger placement notification if both company and package are filled
            if company_name and package:
                notification_sent = trigger_placement_notification(student)
                if notification_sent:
                    flash('Student added and placement notification sent!', 'success')
                else:
                    flash('Student added. Placement notification could not be sent.', 'info')
            else:
                flash('Student added successfully.', 'success')
            
            return redirect(url_for('class_dashboard', class_id=class_id))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding student: {str(e)}', 'danger')
    
    return render_template('add_student.html', class_obj=class_obj)


@app.route('/student/<int:student_id>')
@login_required
def view_student(student_id):
    """View student details"""
    student = Student.query.get_or_404(student_id)
    return render_template('view_student.html', student=student)


@app.route('/student/<int:student_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_student(student_id):
    """Edit student details"""
    student = Student.query.get_or_404(student_id)
    
    if request.method == 'POST':
        # Update student fields
        student.full_name = request.form.get('full_name', '').strip()
        student.phone_number = request.form.get('phone_number', '').strip()
        student.email_id = request.form.get('email_id', '').strip()
        student.mother_tongue = request.form.get('mother_tongue', '').strip()
        student.parent_name = request.form.get('parent_name', '').strip()
        student.parent_phone = request.form.get('parent_phone', '').strip()
        student.parent_email = request.form.get('parent_email', '').strip()
        student.send_whatsapp = request.form.get('send_whatsapp') == '1'
        
        old_company = student.company_name
        old_package = student.package
        
        student.company_name = request.form.get('company_name', '').strip() or None
        student.package = request.form.get('package', '').strip() or None
        
        # Handle file upload
        if 'confirmation_letter' in request.files:
            file = request.files['confirmation_letter']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(f"{student.usn}_{file.filename}")
                filepath = os.path.join(UPLOAD_FOLDER, filename)
                file.save(filepath)
                student.confirmation_letter_path = filepath
        
        try:
            db.session.commit()
            
            # Trigger notification if company/package just filled
            if (not old_company or not old_package) and student.company_name and student.package:
                trigger_placement_notification(student)
                flash('Student updated and placement notification sent!', 'success')
            else:
                flash('Student updated successfully.', 'success')
            
            return redirect(url_for('view_student', student_id=student.id))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating student: {str(e)}', 'danger')
    
    return render_template('edit_student.html', student=student)


@app.route('/student/<int:student_id>/delete', methods=['POST'])
@login_required
def delete_student(student_id):
    """Delete student"""
    student = Student.query.get_or_404(student_id)
    class_id = student.class_id
    
    try:
        # Delete uploaded file if exists
        if student.confirmation_letter_path and os.path.exists(student.confirmation_letter_path):
            os.remove(student.confirmation_letter_path)
        
        db.session.delete(student)
        db.session.commit()
        flash('Student deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting student: {str(e)}', 'danger')
    
    return redirect(url_for('class_dashboard', class_id=class_id))


# ==================== WhatsApp Notifications ====================

@app.route('/initialize-whatsapp', methods=['POST'])
@login_required
def initialize_whatsapp_route():
    """Initialize WhatsApp Web connection"""
    try:
        print("\n" + "="*60)
        print("[*] Initializing WhatsApp Web...")
        print("="*60)
        
        # This will open WhatsApp Web and guide user through QR code
        initialize_whatsapp()
        
        return jsonify({
            'success': True,
            'message': 'WhatsApp Web initialized. Check your browser for QR code.'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error initializing WhatsApp: {str(e)}'
        }), 500


@app.route('/send-whatsapp-notification', methods=['POST'])
@login_required
def send_whatsapp_notification():
    """Send WhatsApp notification to a student"""
    try:
        data = request.get_json()
        student_id = data.get('student_id')
        
        student = Student.query.get_or_404(student_id)
        
        # Check if student has both company and package
        if not student.company_name or not student.package:
            return jsonify({
                'success': False,
                'message': 'Student must have company and package details filled'
            }), 400
        
        # Prepare student data
        student_data = student.to_dict()
        
        # Generate voice message (with error handling for Windows permission issues)
        
        # Note: Voice generation now happens automatically inside send_placement_whatsapp()
        # with translation support, so we don't pre-generate it here anymore
        
        # Send WhatsApp notification
        whatsapp_result = send_placement_whatsapp(student_data)
        
        if whatsapp_result.get('success') if isinstance(whatsapp_result, dict) else whatsapp_result:
            # Update notification status in database
            student.whatsapp_notification_sent = True
            student.notification_sent_at = datetime.utcnow()
            db.session.commit()
            
            return jsonify({
                'success': True,
                'message': 'WhatsApp message sent successfully'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to send WhatsApp message'
            }), 500
    
    except Exception as e:
        db.session.rollback()
        print(f"Error sending WhatsApp notification: {e}")
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500


# ==================== Admin View Routes ====================

@app.route('/admin/classes')
@admin_required
def admin_view_classes():
    """Admin: View all classes"""
    classes = Class.query.all()
    return render_template('admin_view_classes.html', classes=classes)


@app.route('/admin/class/<int:class_id>')
@admin_required
def admin_view_class(class_id):
    """Admin: View class details"""
    class_obj = Class.query.get_or_404(class_id)
    return redirect(url_for('class_dashboard', class_id=class_id))


@app.route('/admin/students')
@admin_required
def admin_view_students():
    """Admin: View all students"""
    students = Student.query.all()
    return render_template('admin_view_students.html', students=students)


# ==================== Error Handlers ====================

@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return render_template('500.html'), 500


# ==================== Main ====================

if __name__ == '__main__':
    with app.app_context():
        # Check if database exists, create if not
        db_path = os.path.join(app.instance_path, 'database.db')
        db_exists = os.path.exists(db_path)
        
        # Create all tables
        db.create_all()
        
        # Create default admin user
        create_default_admin()
        
        # Clear old sessions to force re-login on startup
        clear_old_sessions()
        
        # Print database status
        if db_exists:
            print("[INFO] [OK] Using existing database")
        else:
            print("[INFO] [OK] New database created successfully")
    
    print("""
    ========================================================
    PLACEMENT MANAGEMENT SYSTEM - Flask Application
    ========================================================
    
    [*] Default Admin Credentials:
        Username: admin
        Password: admin
    
    [*] Starting server at http://localhost:5000
    
    [*] Features:
        - Admin Dashboard with full control
        - Teacher Dashboard with class management
        - Student CRUD operations
        - Automatic placement notifications
        - WhatsApp + Voice message automation
    
    [*] WhatsApp Bot Status:
        Starting Node.js bot (Venom-Bot)...
    """)
    
    # Start the Node.js WhatsApp bot in background
    print("[STARTUP] [*] Starting Node.js WhatsApp bot...")
    if bot_manager.start_bot(debug_mode=False):
        print("[STARTUP] [OK] Node.js bot is running on http://localhost:3000")
        print("[STARTUP] [OK] WhatsApp integration ready!")
    else:
        print("[STARTUP] [!] Could not start Node.js bot")
        print("[STARTUP] [!] Make sure Node.js is installed and index.js exists")
        print("[STARTUP] [!] Bot must be started manually for WhatsApp to work")
    
    print("""
    [*] Press Ctrl+C to stop the application (bot will be cleaned up automatically)
    """)
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
