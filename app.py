from flask import Flask, render_template, request, redirect, url_for, flash, session
from datetime import datetime
from models import db, User
from werkzeug.security import check_password_hash
import os
from functools import wraps

# Timestamp helper
from datetime import datetime as _dt
def datetime_tz():
    return _dt.now()


def create_app():
    app = Flask(__name__, instance_relative_config=True)

    # ---------------------- CONFIG ----------------------
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'change-me-in-.env')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
        'DATABASE_URL',
        'sqlite:///' + os.path.join(app.instance_path, 'healthmate.db')
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    with app.app_context():
        db.create_all()

    # ---------------------- GLOBAL VARIABLES ----------------------
    @app.context_processor
    def inject_year():
        return {
            'current_year': datetime_tz().year,
            'user': get_current_user()
        }

    # ---------------------- HELPERS ----------------------
    def login_user(user: User):
        session['user_id'] = user.id
        session['user_name'] = user.name

    def logout_user():
        session.pop('user_id', None)
        session.pop('user_name', None)

    def get_current_user():
        uid = session.get('user_id')
        return User.query.get(uid) if uid else None

    def login_required(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if not get_current_user():
                flash('Please log in to continue.', 'warning')
                return redirect(url_for('login', next=request.path))
            return view(*args, **kwargs)
        return wrapped

    # ---------------------- ROUTES ----------------------

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/home')
    def home():
        return redirect(url_for('index'))

    @app.route('/dashboard')
    @login_required
    def dashboard():
        return render_template('dashboard.html')

    @app.route('/analyze', methods=['GET', 'POST'])
    @login_required
    def analyze():
        result = None
        if request.method == 'POST':
            symptoms = request.form.get('symptoms', '').lower()

            risk = 'Low'
            if any(w in symptoms for w in ['chest pain', 'shortness of breath', 'severe']):
                risk = 'High'
            elif any(w in symptoms for w in ['fever', 'cough', 'headache']):
                risk = 'Moderate'

            result = {
                'risk': risk,
                'advice': 'Consult a qualified clinician for a real diagnosis.',
                'timestamp': datetime_tz().strftime('%Y-%m-%d %H:%M')
            }

            # SAVE RESULT IN SESSION (needed for /result route)
            session['last_result'] = result

        return render_template('analyze.html', result=result)

    # ---------------------- NEW RESULT ROUTE ----------------------
    @app.route('/result')
    @login_required
    def result():
        result = session.get('last_result')

        if not result:
            flash('Please run an analysis first.', 'warning')
            return redirect(url_for('analyze'))

        return render_template('result.html', result=result)

    @app.route('/contact')
    def contact():
        return render_template('contact.html')

    @app.route('/about')
    def about():
        return render_template('about.html')

    # ---------------------- AUTH ----------------------
    @app.route('/signup', methods=['GET', 'POST'])
    def signup():
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            email = request.form.get('email', '').strip().lower()
            password = request.form.get('password', '')

            if not (name and email and password):
                flash('All fields are required.', 'danger')
                return redirect(url_for('signup'))

            if User.query.filter_by(email=email).first():
                flash('Email already registered.', 'warning')
                return redirect(url_for('login'))

            user = User.create(name=name, email=email, password=password)
            db.session.add(user)
            db.session.commit()

            flash('Signup successful! Please login.', 'success')
            return redirect(url_for('login'))

        return render_template('signup.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            email = request.form.get('email', '').strip().lower()
            password = request.form.get('password', '')

            user = User.query.filter_by(email=email).first()

            if not user or not check_password_hash(user.password_hash, password):
                flash('Invalid email or password.', 'danger')
                return redirect(url_for('login'))

            login_user(user)
            flash(f'Welcome back, {user.name}!', 'success')

            return redirect(request.args.get('next') or url_for('dashboard'))

        return render_template('login.html')

    @app.route('/logout')
    def logout():
        logout_user()
        flash('Logged out successfully.', 'info')
        return redirect(url_for('index'))

    return app


# ---------------------- RUN APP ----------------------
app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=8000)
