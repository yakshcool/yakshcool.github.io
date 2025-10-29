# Yaksh Heritage - CS50x Final Project
#### Video Demo:  <https://youtu.be/B7fRZm-s6WQ>
#### Description:
Yaksh Heritage is a comprehensive web application designed to help users discover, preserve, and connect with their family heritage. Built as a final project for Harvard's CS50x course, this platform enables users to create digital family trees, connect with relatives, and maintain their family legacy through an intuitive and secure web interface.

🌟 Key Features

- User Registration & Authentication: Secure user accounts with unique heritage IDs
- Family Tree Management: Build and visualize family connections
- Profile Management: Personal profiles with photos and biographical information
- Family Search: Find family members using unique heritage IDs
- Relationship Tracking: Establish ancestor/descendant relationships
- Secure File Uploads: Profile photo management with validation
- Responsive Design: Mobile-friendly interface

🛠️ Technologies Used

- Backend: Python with Flask framework
- Database: SQLite with SQLAlchemy-style operations
- Frontend: HTML5, CSS3, JavaScript (ES6+)
- Security: Werkzeug for password hashing and authentication
- File Handling: Secure file uploads with Pillow compatibility
- Styling: Custom CSS with responsive design principles

📁 Project Structure

yaksh-heritage/
│
├── yaksh_app.py              # Main Flask application
├── database.py               # Database models and operations
├── requirements.txt          # Python dependencies
│
├── templates/                # HTML templates
│   ├── layout.html          # Base template
│   ├── index.html           # Landing page
│   ├── register.html        # User registration
│   ├── login.html           # User login
│   ├── dashboard.html       # User dashboard
│   ├── profile.html         # Profile management
│   ├── search.html          # Family member search
│   └── connection.html      # Family connections
│
├── static/                  # Static assets
│   ├── yaksh_style.css     # Main stylesheet
│   ├── yaksh_script.js     # JavaScript functionality
│   └── uploads/            # User-uploaded photos
│
└── heritage.db             # SQLite database (created automatically)

🚀 Installation & Setup

Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

Step-by-Step Installation

1. Clone or Download the Project
   # If using git
   git clone <repository-url>
   cd yaksh-heritage

2. Install Dependencies
   pip install -r requirements.txt

3. Initialize the Database
   python yaksh_app.py
   The database will be created automatically on first run.

4. Run the Application
   python yaksh_app.py

5. Access the Application
   Open your web browser and navigate to:
   http://127.0.0.1:5000

🎯 Usage Guide

Getting Started

1. Registration: Create a new account with username, email, and password
2. Profile Setup: Complete your profile with personal information and photo
3. Get Your Heritage ID: Each user receives a unique 8-character ID for family connections

Core Features

🔍 Finding Family Members
1. Navigate to the Search page
2. Enter a family member's unique heritage ID
3. View their profile and establish connections

👨‍👩‍👧‍👦 Establishing Relationships
- Ancestor: Someone you descend from (parents, grandparents)
- Descendant: Someone who descends from you (children, grandchildren)

📸 Profile Management
- Upload profile photos (PNG, JPG, JPEG, GIF)
- Add biographical information
- Update personal details

🗄️ Database Schema

Users Table
- id: Primary key
- unique_id: 8-character unique heritage identifier
- username: Unique username
- email: Unique email address
- password_hash: Securely hashed password
- full_name: User's full name
- photo_path: Profile photo file path
- birth_date: Date of birth
- birth_place: Place of birth
- bio: Biography text
- created_at: Account creation timestamp

Relationships Table
- id: Primary key
- ancestor_id: Reference to ancestor user
- descendant_id: Reference to descendant user
- relationship_type: Type of relationship
- created_at: Connection timestamp

🔒 Security Features

- Password hashing using Werkzeug security
- SQL injection prevention through parameterized queries
- File upload validation and secure filename handling
- Session-based authentication
- Cross-site request forgery protection

🌐 API Endpoints

Method | Endpoint | Description
GET | / | Homepage/Landing page
GET/POST | /register | User registration
GET/POST | /login | User authentication
GET | /dashboard | User dashboard
GET/POST | /profile | Profile management
GET/POST | /search | Family member search
GET/POST | /connect/<unique_id> | Establish family connections
GET | /logout | User logout

🎨 Design Philosophy

The application follows a user-centric design with:
- Intuitive Navigation: Clear menu structure and user flows
- Responsive Layout: Works on desktop, tablet, and mobile devices
- Accessibility: High contrast colors and keyboard navigation support
- Visual Feedback: Interactive elements with hover and focus states

🐛 Troubleshooting

Common Issues

1. Database Errors
   - Delete heritage.db and restart the application
   - Check file permissions in the project directory

2. Photo Upload Issues
   - Ensure static/uploads/ directory exists
   - Check file size (max 16MB) and format requirements

3. Port Already in Use
   # Kill process on port 5000
   sudo lsof -t -i tcp:5000 | xargs kill -9

📝 Future Enhancements

- [ ] Family tree visualization
- [ ] Historical timeline features
- [ ] Document and media storage
- [ ] Advanced search filters
- [ ] Family story sharing
- [ ] Multi-language support
- [ ] Advanced privacy controls

👨‍💻 Development

Adding New Features
1. Update database schema in init_db()
2. Create new route handlers in yaksh_app.py
3. Add corresponding HTML templates
4. Update CSS and JavaScript as needed

Code Style
- Follow PEP 8 for Python code
- Use semantic HTML5 elements
- Implement responsive CSS patterns
- Maintain consistent naming conventions

📄 License

This project was developed as part of Harvard's CS50x course requirements.

👥 Acknowledgments

- Harvard CS50x teaching staff
- Flask and SQLite documentation communities
- Open-source web development resources

---

Note: This is a educational project developed for CS50x. For production use, consider implementing additional security measures, database optimizations, and error handling.
