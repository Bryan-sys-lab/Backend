# 🚀 Portfolio Backend API

A modern, full-featured Flask-based REST API built to power a professional portfolio website. This backend provides comprehensive management for projects, experience, education, social links, and dynamic content—all with secure admin authentication and real-time email capabilities.

---

## ✨ Features

- **📂 Project Management** - Create, read, update, and delete portfolio projects with rich metadata
- **💼 Career Timeline** - Manage work experience with company details, locations, and descriptions
- **🎓 Educational Background** - Track educational credentials and academic achievements
- **🔗 Social Media Integration** - Link social profiles with customizable icons
- **📄 Dynamic Content** - Store and manage flexible "About" sections with categories and icons
- **📧 Contact Form Integration** - Receive messages directly via email with Flask-Mail
- **🔐 Secure Admin Panel** - Password-protected endpoints for content management
- **🖼️ Media Management** - Upload and serve project images and files
- **🌍 CORS Support** - Ready for integration with any frontend framework
- **📱 Production Ready** - Includes Gunicorn configuration for deployment

---

## 🛠️ Tech Stack

- **Framework:** Flask 3.1.1
- **Database:** SQLAlchemy 2.0 with SQLite
- **ORM:** Flask-SQLAlchemy
- **Authentication:** Werkzeug Security (password hashing)
- **Email Service:** Flask-Mail
- **Deployment:** Gunicorn
- **Environment:** Python-dotenv

---

## 📋 API Endpoints

### Projects
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/Projects` | ❌ | Fetch all projects |
| POST | `/api/Projects` | ✅ | Create new project (supports file uploads) |
| PUT | `/api/Projects/<id>` | ✅ | Update project details |
| DELETE | `/api/Projects/<id>` | ✅ | Delete a project |

### Experience
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/Experience` | ❌ | Fetch all work experience |
| POST | `/api/Experience` | ✅ | Add new experience |
| PUT | `/api/Experience/<id>` | ✅ | Update experience |
| DELETE | `/api/Experience/<id>` | ✅ | Remove experience |

### Education
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/Education` | ❌ | Fetch all education records |
| POST | `/api/Education` | ✅ | Add education entry |
| PUT | `/api/Education/<id>` | ✅ | Update education |
| DELETE | `/api/Education/<id>` | ✅ | Remove education |

### Social Links
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/Social` | ❌ | Fetch all social profiles |
| POST | `/api/Social` | ✅ | Add social link |
| PUT | `/api/Social/<id>` | ✅ | Update social link |
| DELETE | `/api/Social/<id>` | ✅ | Remove social link |

### About Section
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/About` | ❌ | Fetch about content |
| POST | `/api/About` | ✅ | Create about entry |
| PUT | `/api/About/<id>` | ✅ | Update about section |
| DELETE | `/api/About/<id>` | ✅ | Delete about entry |

### Contact & Utilities
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/Contact` | ❌ | Submit contact form message |
| GET | `/auth-check` | ✅ | Verify admin authentication |
| GET | `/api/welcome` | ❌ | Welcome message |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip or poetry
- SQLite (included with Python)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Bryan-sys-lab/Backend.git
   cd Backend
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your settings:
   ```env
   # Admin credentials (generate hash with werkzeug)
   ADMIN_USERNAME=your_admin_username
   ADMIN_PASSWORD_HASH=pbkdf2:sha256:YOUR_HASH_HERE
   
   # Email configuration
   MAIL_SERVER=smtp.gmail.com
   MAIL_PORT=587
   MAIL_USERNAME=your_email@gmail.com
   MAIL_PASSWORD=your_app_password
   MAIL_DEFAULT_SENDER=your_email@gmail.com
   MAIL_USE_TLS=True
   ```

5. **Initialize the database**
   ```bash
   python init_db.py
   ```

6. **Run the development server**
   ```bash
   python app.py
   ```
   
   Server runs on `http://localhost:5000`

---

## 🔐 Admin Authentication

The API uses HTTP Basic Authentication for protected endpoints. To authenticate:

```bash
curl -u username:password http://localhost:5000/auth-check
```

### Generating a Password Hash

```python
from werkzeug.security import generate_password_hash
print(generate_password_hash("your_password"))
```

Copy the generated hash to your `.env` file as `ADMIN_PASSWORD_HASH`.

---

## 📤 File Uploads

Project images and files are uploaded to the `static/uploads/` directory. The API returns URLs for easy frontend integration:

```json
{
  "image": "/static/uploads/project-banner.jpg",
  "files": ["/static/uploads/project-report.pdf"]
}
```

---

## 📧 Email Configuration

The contact form uses Flask-Mail to send messages. Supported SMTP providers:
- **Gmail** - Use App Password (not regular password)
- **SendGrid** - SMTP relay
- **Custom SMTP** - Any server you configure

---

## 🗄️ Database Models

### Project
```python
id, name, description, tech[], link, github_link, image, files[]
```

### Experience
```python
id, title, company, location, start, end, description
```

### Education
```python
id, degree, institution, start, end, description
```

### Social
```python
id, name, url, icon
```

### About
```python
id, title, content, icon, category
```

---

## 🌐 CORS Configuration

All endpoints support Cross-Origin requests by default. Modify `app.py` to restrict origins if needed:

```python
CORS(app, resources={r"/api/*": {"origins": ["https://yourfrontend.com"]}})
```

---

## 🚀 Deployment

### Local Production
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Procfile (Heroku)
```procfile
web: gunicorn -w 4 -b 0.0.0.0:$PORT app:app
```

### Environment Variables on Server
Set all `.env` variables in your deployment platform (Heroku Config Vars, Railway Variables, etc.)

---

## 📝 Example Requests

### Create a Project
```bash
curl -u admin:password -F "name=My Project" \
  -F "description=An awesome project" \
  -F "tech[]=Python" -F "tech[]=React" \
  -F "link=https://project.com" \
  -F "image=@screenshot.jpg" \
  http://localhost:5000/api/Projects
```

### Get All Projects
```bash
curl http://localhost:5000/api/Projects
```

### Submit Contact Form
```bash
curl -X POST http://localhost:5000/api/Contact \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com","message":"Hello!"}'
```

---

## 🔧 Development

### Database Migrations
```bash
flask db init
flask db migrate -m "Add new column"
flask db upgrade
```

### Logging
Logs are configured at `INFO` level. Check `nohup.out` for server logs.

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests with improvements.

---

## 💬 Support

For issues, questions, or suggestions, please open an issue on GitHub or contact the maintainer.

---

**Made with ❤️ by Bryan-sys-lab**
