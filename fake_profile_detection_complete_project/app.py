
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import joblib
import numpy as np
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-fake-profile-detection'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///fake_profile_app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Load the trained model and scaler
model = joblib.load(os.path.join('models', 'fake_profile_model.pkl'))
scaler = joblib.load(os.path.join('models', 'scaler.pkl'))

# Load feature importance data
feature_importance_df = pd.read_csv(os.path.join('data', 'feature_importance.csv'))

# User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Profile analysis model
class ProfileAnalysis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    profile_data = db.Column(db.Text, nullable=False)
    prediction = db.Column(db.String(20), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Create tables
with app.app_context():
    db.create_all()

    # Create admin user if doesn't exist
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin_user = User(
            username='admin',
            password=generate_password_hash('admin123'),
            is_admin=True
        )
        db.session.add(admin_user)
        db.session.commit()

@app.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            flash('Passwords do not match!')
            return render_template('register.html')

        if User.query.filter_by(username=username).first():
            flash('Username already exists!')
            return render_template('register.html')

        user = User(
            username=username,
            password=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()

        flash('Registration successful! Please login.')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['is_admin'] = user.is_admin

            if user.is_admin:
                return redirect(url_for('admin_dashboard'))
            else:
                return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!')

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully!')
    return redirect(url_for('home'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Get user's recent analyses
    user_analyses = ProfileAnalysis.query.filter_by(user_id=session['user_id']).order_by(ProfileAnalysis.created_at.desc()).limit(10).all()

    return render_template('dashboard.html', analyses=user_analyses, feature_importance=feature_importance_df)

@app.route('/analyze', methods=['GET', 'POST'])
def analyze():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        try:
            # Get form data
            follower_count = int(request.form['follower_count'])
            following_count = int(request.form['following_count'])
            posts_count = int(request.form['posts_count'])
            bio_length = int(request.form['bio_length'])
            username_length = int(request.form['username_length'])
            has_profile_pic = int(request.form['has_profile_pic'])
            is_private = int(request.form['is_private'])
            is_verified = int(request.form['is_verified'])
            external_url = int(request.form['external_url'])
            username_has_number = int(request.form['username_has_number'])

            # Create feature array
            features = np.array([[
                follower_count, following_count, posts_count, bio_length,
                username_length, has_profile_pic, is_private, is_verified,
                external_url, username_has_number
            ]])

            # Scale features
            features_scaled = scaler.transform(features)

            # Make prediction
            prediction = model.predict(features_scaled)[0]
            confidence = model.predict_proba(features_scaled)[0].max()

            # Store analysis
            analysis = ProfileAnalysis(
                user_id=session['user_id'],
                profile_data=str(request.form.to_dict()),
                prediction='Fake' if prediction == 1 else 'Real',
                confidence=confidence
            )
            db.session.add(analysis)
            db.session.commit()

            return render_template('result.html', 
                                 prediction='Fake' if prediction == 1 else 'Real',
                                 confidence=confidence*100,
                                 features=request.form.to_dict(),
                                 feature_importance=feature_importance_df)

        except Exception as e:
            flash(f'Error in analysis: {str(e)}')
            return render_template('analyze.html')

    return render_template('analyze.html')

@app.route('/admin')
def admin_dashboard():
    if 'user_id' not in session or not session.get('is_admin'):
        flash('Admin access required!')
        return redirect(url_for('login'))

    users = User.query.all()
    analyses = ProfileAnalysis.query.order_by(ProfileAnalysis.created_at.desc()).limit(20).all()

    return render_template('admin.html', users=users, analyses=analyses)

@app.route('/admin/edit_user/<int:user_id>', methods=['POST'])
def edit_user(user_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return jsonify({'error': 'Unauthorized'}), 403

    user = User.query.get(user_id)
    if user:
        user.username = request.form['username']
        if request.form['password']:
            user.password = generate_password_hash(request.form['password'])
        db.session.commit()
        flash('User updated successfully!')

    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete_user/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    if 'user_id' not in session or not session.get('is_admin'):
        return jsonify({'error': 'Unauthorized'}), 403

    user = User.query.get(user_id)
    if user and user.username != 'admin':  # Don't delete admin user
        # Delete user's analyses first
        ProfileAnalysis.query.filter_by(user_id=user_id).delete()
        db.session.delete(user)
        db.session.commit()
        flash('User deleted successfully!')

    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
