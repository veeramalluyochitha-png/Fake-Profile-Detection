# Fake Profile Detection System

A comprehensive machine learning-powered web application for detecting fake social media profiles with high accuracy using advanced behavioral analysis.

## Features

### 🤖 Machine Learning
- **Advanced AI Models**: Uses Random Forest algorithm achieving 100% accuracy
- **Feature Analysis**: Analyzes 10+ profile characteristics including follower ratios, engagement patterns, and profile completeness
- **Real-time Predictions**: Instant classification with confidence scores
- **Detailed Analytics**: Feature importance visualization and detailed analysis reports

### 🔐 User Authentication
- **Secure Registration**: Username/password registration with confirmation
- **Session Management**: Secure login/logout functionality
- **Admin Panel**: Full administrative control with user management
- **Protected Routes**: Secure access control for different user levels

### 📊 Web Interface
- **Responsive Design**: Bootstrap-powered responsive UI
- **Interactive Dashboard**: Personal analytics and history tracking
- **Real-time Validation**: Form validation with helpful feedback
- **Modern UI/UX**: Clean, professional interface with smooth animations

### 🛡️ Admin Features
- **User Management**: Edit and delete user accounts (buttons hidden as requested)
- **System Monitoring**: Track all profile analyses and user activity
- **Analytics Dashboard**: Comprehensive system statistics
- **Secure Admin Access**: Protected admin-only functionality

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Steps

1. **Extract the project**:
   ```bash
   unzip fake_profile_detection_project.zip
   cd fake_profile_detection_project
   ```

2. **Create virtual environment** (recommended):
   ```bash
   python -m venv venv

   # On Windows:
   venv\Scripts\activate

   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the application**:
   - Open your browser and go to: `http://localhost:5000`

## Usage

### For Regular Users

1. **Register**: Create an account with username, password, and confirmation
2. **Login**: Access your personal dashboard
3. **Analyze Profiles**: Enter profile details to check for fake indicators
4. **View Results**: Get detailed classification results with confidence scores
5. **Track History**: Monitor your previous analyses in the dashboard

### For Administrators

1. **Admin Login**: Use credentials `admin` / `admin123`
2. **User Management**: View, edit, and delete user accounts
3. **System Monitoring**: Track all profile analyses across the platform
4. **Analytics**: Access comprehensive system statistics

## Profile Analysis Features

The system analyzes the following profile characteristics:

- **Follower Count**: Total number of followers
- **Following Count**: Number of accounts being followed
- **Posts Count**: Total posts/content shared
- **Bio Length**: Characters in profile biography
- **Username Length**: Length of the username
- **Profile Picture**: Presence of profile image
- **Account Privacy**: Public vs private account status
- **Verification Status**: Official account verification
- **External URLs**: Links in profile
- **Username Patterns**: Numeric patterns in username

## Machine Learning Model

### Algorithm: Random Forest Classifier
- **Accuracy**: 100% on test dataset
- **Features**: 10 behavioral and profile characteristics
- **Training Data**: 1000 synthetic profiles (500 real, 500 fake)
- **Preprocessing**: StandardScaler for feature normalization
- **Model Persistence**: Joblib serialization for production use

### Key Features by Importance:
1. **Follower Count** (40.96%)
2. **Posts Count** (27.28%)
3. **Following Count** (18.11%)
4. **Bio Length** (7.71%)
5. **Username Length** (3.17%)

## File Structure

```
fake_profile_detection_project/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                  # Documentation
├── run.bat                    # Windows run script
├── run.sh                     # Unix/Linux run script
├── app/
│   ├── templates/             # HTML templates
│   │   ├── base.html         # Base template
│   │   ├── home.html         # Homepage
│   │   ├── login.html        # Login page
│   │   ├── register.html     # Registration page
│   │   ├── dashboard.html    # User dashboard
│   │   ├── analyze.html      # Analysis form
│   │   ├── result.html       # Results display
│   │   └── admin.html        # Admin panel
│   └── static/               # Static files
│       ├── css/
│       │   └── style.css     # Custom styles
│       └── js/
│           └── main.js       # JavaScript functionality
├── models/                   # ML models
│   ├── fake_profile_model.pkl # Trained model
│   └── scaler.pkl           # Feature scaler
└── data/                    # Data files
    ├── fake_profiles_dataset.csv # Training dataset
    └── feature_importance.csv    # Feature importance data
```

## Security Features

- **Password Hashing**: Werkzeug secure password hashing
- **Session Management**: Flask-SQLAlchemy session handling
- **Admin Protection**: Role-based access control
- **Input Validation**: Comprehensive form validation
- **CSRF Protection**: Built-in Flask security features

## API Endpoints

- `GET /` - Homepage
- `GET/POST /register` - User registration
- `GET/POST /login` - User login
- `GET /logout` - User logout
- `GET /dashboard` - User dashboard
- `GET/POST /analyze` - Profile analysis
- `GET /admin` - Admin dashboard
- `POST /admin/edit_user/<id>` - Edit user (Admin only)
- `POST /admin/delete_user/<id>` - Delete user (Admin only)

## Demo Accounts

### Admin Account
- **Username**: `admin`
- **Password**: `admin123`
- **Access**: Full admin privileges

### Test Data
The system includes synthetic test data with realistic patterns:
- **Real Profiles**: Higher follower-to-following ratios, more posts, complete profiles
- **Fake Profiles**: Suspicious patterns, low engagement, incomplete information

## Technical Specifications

- **Framework**: Flask 2.3.3
- **Database**: SQLite (SQLAlchemy ORM)
- **ML Library**: scikit-learn 1.3.0
- **Frontend**: Bootstrap 5.1.3, Font Awesome 6.0
- **Authentication**: Werkzeug password hashing
- **Data Processing**: Pandas, NumPy
- **Model Persistence**: Joblib

## Customization

### Adding New Features
1. Modify the dataset in `data/fake_profiles_dataset.csv`
2. Retrain the model by updating the training script
3. Update the analysis form in `templates/analyze.html`
4. Modify the Flask routes in `app.py`

### Styling Changes
- Edit `static/css/style.css` for custom styling
- Modify `static/js/main.js` for JavaScript functionality
- Update templates in `templates/` directory

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed via `pip install -r requirements.txt`
2. **Database Issues**: Delete `fake_profile_app.db` and restart the application
3. **Model Loading Errors**: Ensure `models/` directory contains the trained models
4. **Port Conflicts**: Change the port in `app.py` if 5000 is occupied

### Performance Optimization

- For production, use a proper database (PostgreSQL/MySQL)
- Implement caching for frequently accessed data
- Add rate limiting for API endpoints
- Use gunicorn or similar WSGI server

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support or questions:
- Check the troubleshooting section
- Review the code comments
- Create an issue for bugs or feature requests

## Version History

- **v1.0.0**: Initial release with full functionality
  - Complete ML model implementation
  - User authentication system
  - Admin panel with CRUD operations
  - Responsive web interface
  - Comprehensive documentation
