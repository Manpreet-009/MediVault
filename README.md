# MediVault - Patient Medical Records Management System

A Flask-based web application for managing patient medical records with secure access and emergency information visibility.

## Features

- 🔐 Secure login system
- 👥 Add, edit, and delete patient records
- 📄 Document upload and storage
- 🩺 Patient profile management
- 🚨 Emergency access to critical patient information
- 🔍 Search and filter patients

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/MediVault.git
cd MediVault
```

### 2. Create a Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app.py
```

The application will start at `http://localhost:5000`

## Default Login Credentials

- **Username:** admin
- **Password:** 1234

**⚠️ Important:** Change these credentials before deploying to production!

## Project Structure

```
MediVault/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── static/
│   ├── style.css         # Styling
│   └── uploads/          # Patient document uploads
└── templates/
    ├── index.html        # Home page
    ├── login.html        # Login page
    ├── dashboard.html    # Patient list
    ├── add_patient.html  # Add patient form
    ├── edit_patient.html # Edit patient form
    ├── patient_profile.html  # Patient details
    └── emergency.html    # Emergency access page
```

## Usage

1. **Login:** Navigate to `/login` and use default credentials
2. **Add Patient:** Click "Add Patient" and fill in the form
3. **View Patients:** See all patients on the dashboard
4. **Edit/Delete:** Manage patient information
5. **Emergency Access:** View critical info without login at `/emergency`
6. **Upload Documents:** Attach medical documents when adding/editing patients

## Deployment Options

### Heroku
1. Create a `Procfile`:
```
web: python app.py
```

2. Deploy:
```bash
heroku login
heroku create your-app-name
git push heroku main
```

### PythonAnywhere
1. Upload files to PythonAnywhere
2. Set up a virtual environment
3. Configure WSGI file to point to your Flask app

### Docker
Create a `Dockerfile`:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## Security Recommendations

Before production deployment:

1. ✅ Change default login credentials
2. ✅ Use environment variables for secrets (create `.env` file)
3. ✅ Implement proper database instead of in-memory storage
4. ✅ Add password hashing (bcrypt/werkzeug)
5. ✅ Enable HTTPS
6. ✅ Implement database backups
7. ✅ Add input validation and sanitization

## Environment Variables

Create a `.env` file:
```
FLASK_SECRET_KEY=your-secret-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=your-secure-password
FLASK_ENV=production
```

## Contributing

Feel free to submit issues and enhancement requests!

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open a GitHub issue.

---

**Made with ❤️ for patient care management**
