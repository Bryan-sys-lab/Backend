import os
import logging
from flask import Flask, request, jsonify, send_from_directory, url_for
from flask_cors import CORS
from flask_mail import Mail, Message
from flask_migrate import Migrate
from werkzeug.security import check_password_hash
from werkzeug.utils import secure_filename
from functools import wraps
from dotenv import load_dotenv

from models import db, Project, Experience, Education, Social, About

# Load environment variables
load_dotenv()

# Flask app setup
app = Flask(__name__, static_folder="static", static_url_path="/")
CORS(app)

# Upload folder setup
UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Config
app.config.update(
    SQLALCHEMY_DATABASE_URI="sqlite:///projects.db",
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
    MAIL_SERVER=os.getenv("MAIL_SERVER"),
    MAIL_PORT=int(os.getenv("MAIL_PORT") or 587),
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),
    MAIL_DEFAULT_SENDER=os.getenv("MAIL_DEFAULT_SENDER"),
    MAIL_USE_TLS=os.getenv("MAIL_USE_TLS", "True") == "True",
    MAIL_USE_SSL=os.getenv("MAIL_USE_SSL", "False") == "True",
    UPLOAD_FOLDER=UPLOAD_FOLDER
)
# Logging
logging.basicConfig(level=logging.INFO)

# Admin auth
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD_HASH = os.getenv("ADMIN_PASSWORD_HASH")
if not ADMIN_USERNAME or not ADMIN_PASSWORD_HASH:
    raise ValueError("ADMIN_USERNAME and ADMIN_PASSWORD_HASH must be set in .env")

def require_auth(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        auth = request.authorization
        if not auth or auth.username != ADMIN_USERNAME or not check_password_hash(ADMIN_PASSWORD_HASH, auth.password):
            return jsonify({"error": "Unauthorized"}), 401
        return func(*args, **kwargs)
    return wrapper

@app.route('/auth-check', methods=['GET'])
@require_auth
def auth_check():
    return jsonify({"message": "Authenticated"}), 200

# Extensions
mail = Mail(app)
db.init_app(app)
migrate = Migrate(app, db)

# === PROJECTS ===
@app.route("/api/Projects", methods=["GET"])
def get_projects():
    projects = Project.query.all()
    return jsonify([{
        "id": p.id,
        "name": p.name,
        "description": p.description,
        "tech": p.tech,
        "link": p.link,
        "github_link": p.github_link,
        "image": url_for('static', filename=f"uploads/{p.image}") if p.image else None,
        "files": [url_for('static', filename=f"uploads/{f}") for f in p.files] if p.files else []
    } for p in projects]), 200

@app.route("/api/Projects", methods=["POST"])
@require_auth
def add_project():
    name = request.form.get("name")
    description = request.form.get("description")
    tech = request.form.getlist("tech[]") or request.form.get("tech")
    link = request.form.get("link")
    github_link = request.form.get("github_link")
    image = request.files.get("image")
    files = request.files.getlist("files")

    if isinstance(tech, str):
        tech = [t.strip() for t in tech.split(",") if t.strip()]

    filename = None
    if image:
        filename = secure_filename(image.filename)
        image.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    file_paths = []
    for file in files:
        if file:
            f_name = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], f_name))
            file_paths.append(f_name)

    new_project = Project(name=name, description=description, tech=tech, link=link, github_link=github_link, image=filename, files=file_paths)
    db.session.add(new_project)
    db.session.commit()

    return jsonify({
        "id": new_project.id,
        "name": new_project.name,
        "description": new_project.description,
        "tech": new_project.tech,
        "link": new_project.link,
        "github_link": new_project.github_link,
        "image": url_for('static', filename=f"uploads/{filename}") if filename else None,
        "files": [url_for('static', filename=f"uploads/{f}") for f in file_paths]
    }), 201

@app.route("/api/Projects/<int:project_id>", methods=["DELETE"])
@require_auth
def delete_project(project_id):
    project = Project.query.get(project_id)
    if not project:
        return jsonify({"error": "Project not found"}), 404
    db.session.delete(project)
    db.session.commit()
    return jsonify({"message": "Project deleted"}), 200

@app.route("/api/Projects/<int:project_id>", methods=["PUT"])
@require_auth
def update_project(project_id):
    project = Project.query.get(project_id)
    if not project:
        return jsonify({"error": "Project not found"}), 404
    data = request.get_json()
    project.name = data.get("name", project.name)
    project.description = data.get("description", project.description)
    project.tech = data.get("tech", project.tech)
    project.link = data.get("link", project.link)
    project.github_link = data.get("github_link", project.github_link)
    db.session.commit()
    return jsonify({"message": "Project updated"}), 200

# === EXPERIENCE ===
@app.route("/api/Experience", methods=["GET"])
def get_experience():
    experience = Experience.query.all()
    return jsonify([{
        "id": e.id,
        "title": e.title,
        "company": e.company,
        "location": e.location,
        "start": e.start,
        "end": e.end,
        "description": e.description
    } for e in experience]), 200

@app.route("/api/Experience", methods=["POST"])
@require_auth
def add_experience():
    data = request.get_json() if request.is_json else request.form

    exp = Experience(
        title=data["title"],
        company=data["company"],
        location=data.get("location"),
        start=data["start"],
        end=data.get("end"),
        description=data.get("description")
    )
    db.session.add(exp)
    db.session.commit()
    return jsonify({
        "id": exp.id,
        "title": exp.title,
        "company": exp.company,
        "location": exp.location,
        "start": exp.start,
        "end": exp.end,
        "description": exp.description
    }), 201


@app.route("/api/Experience/<int:exp_id>", methods=["DELETE"])
@require_auth
def delete_experience(exp_id):
    exp = Experience.query.get(exp_id)
    if not exp:
        return jsonify({"error": "Experience not found"}), 404
    db.session.delete(exp)
    db.session.commit()
    return jsonify({"message": "Experience deleted"}), 200

@app.route("/api/Experience/<int:exp_id>", methods=["PUT"])
@require_auth
def update_experience(exp_id):
    exp = Experience.query.get(exp_id)
    if not exp:
        return jsonify({"error": "Experience not found"}), 404
    data = request.get_json()
    exp.title = data.get("title", exp.title)
    exp.company = data.get("company", exp.company)
    exp.location = data.get("location", exp.location)
    exp.start = data.get("start", exp.start)
    exp.end = data.get("end", exp.end)
    exp.description = data.get("description", exp.description)
    db.session.commit()
    return jsonify({"message": "Experience updated"}), 200

# === EDUCATION ===
@app.route("/api/Education", methods=["GET"])
def get_education():
    education = Education.query.all()
    return jsonify([{
        "id": e.id,
        "degree": e.degree,
        "institution": e.institution,
        "start": e.start,
        "end": e.end,
        "description": e.description
    } for e in education]), 200

@app.route("/api/Education", methods=["POST"])
@require_auth
def add_education():
    data = request.get_json() if request.is_json else request.form

    edu = Education(
        degree=data["degree"],
        institution=data["institution"],
        start=data["start"],
        end=data.get("end"),
        description=data.get("description")
    )
    db.session.add(edu)
    db.session.commit()
    return jsonify({
        "id": edu.id,
        "degree": edu.degree,
        "institution": edu.institution,
        "start": edu.start,
        "end": edu.end,
        "description": edu.description
    }), 201


@app.route("/api/Education/<int:edu_id>", methods=["DELETE"])
@require_auth
def delete_education(edu_id):
    edu = Education.query.get(edu_id)
    if not edu:
        return jsonify({"error": "Education not found"}), 404
    db.session.delete(edu)
    db.session.commit()
    return jsonify({"message": "Education deleted"}), 200

@app.route("/api/Education/<int:edu_id>", methods=["PUT"])
@require_auth
def update_education(edu_id):
    edu = Education.query.get(edu_id)
    if not edu:
        return jsonify({"error": "Education not found"}), 404
    data = request.get_json()
    edu.degree = data.get("degree", edu.degree)
    edu.institution = data.get("institution", edu.institution)
    edu.start = data.get("start", edu.start)
    edu.end = data.get("end", edu.end)
    edu.description = data.get("description", edu.description)
    db.session.commit()
    return jsonify({"message": "Education updated"}), 200

# === SOCIAL ===
@app.route("/api/Social", methods=["GET"])
def get_social():
    socials = Social.query.all()
    return jsonify([{
        "id": s.id,
        "name": s.name,
        "url": s.url,
        "icon": s.icon
    } for s in socials]), 200

@app.route("/api/Social", methods=["POST"])
@require_auth
def add_social():
    data = request.get_json() if request.is_json else request.form

    social = Social(
        name=data["name"],
        url=data["url"],
        icon=data.get("icon")
    )
    db.session.add(social)
    db.session.commit()
    return jsonify({
        "id": social.id,
        "name": social.name,
        "url": social.url,
        "icon": social.icon
    }), 201

@app.route("/api/Social/<int:social_id>", methods=["DELETE"])
@require_auth
def delete_social(social_id):
    social = Social.query.get(social_id)
    if not social:
        return jsonify({"error": "Social not found"}), 404
    db.session.delete(social)
    db.session.commit()
    return jsonify({"message": "Social deleted"}), 200

@app.route("/api/Social/<int:social_id>", methods=["PUT"])
@require_auth
def update_social(social_id):
    social = Social.query.get(social_id)
    if not social:
        return jsonify({"error": "Social not found"}), 404
    data = request.get_json()
    social.name = data.get("name", social.name)
    social.url = data.get("url", social.url)
    social.icon = data.get("icon", social.icon)
    db.session.commit()
    return jsonify({"message": "Social updated"}), 200

# === ABOUT ===
@app.route("/api/About", methods=["GET"])
def get_about():
    abouts = About.query.all()
    return jsonify([{
        "id": a.id,
        "title": a.title,
        "content": a.content,
        "icon": a.icon,
        "category": a.category
    } for a in abouts]), 200

@app.route("/api/About", methods=["POST"])
@require_auth
def add_about():
    data = request.get_json() if request.is_json else request.form

    about = About(
        title=data["title"],
        content=data.get("content"),
        icon=data.get("icon"),
        category=data.get("category")
    )
    db.session.add(about)
    db.session.commit()
    return jsonify({
        "id": about.id,
        "title": about.title,
        "content": about.content,
        "icon": about.icon,
        "category": about.category
    }), 201

@app.route("/api/About/<int:about_id>", methods=["DELETE"])
@require_auth
def delete_about(about_id):
    about = About.query.get(about_id)
    if not about:
        return jsonify({"error": "About not found"}), 404
    db.session.delete(about)
    db.session.commit()
    return jsonify({"message": "About deleted"}), 200

@app.route("/api/About/<int:about_id>", methods=["PUT"])
@require_auth
def update_about(about_id):
    about = About.query.get(about_id)
    if not about:
        return jsonify({"error": "About not found"}), 404
    data = request.get_json()
    about.title = data.get("title", about.title)
    about.content = data.get("content", about.content)
    about.icon = data.get("icon", about.icon)
    about.category = data.get("category", about.category)
    db.session.commit()
    return jsonify({"message": "About updated"}), 200

# === CONTACT ===
@app.route("/api/Contact", methods=["POST"])
def contact():
    data = request.get_json() if request.is_json else request.form
    name = data.get("name")
    email = data.get("email")
    message = data.get("message")
    if not name or not email or not message:
        return jsonify({"error": "All fields are required"}), 400
    msg = Message(
        subject="New Contact from Portfolio",
        recipients=[os.getenv("MAIL_USERNAME")],
        body=f"From: {name} <{email}>\n\n{message}"
    )
    mail.send(msg)
    return jsonify({"status": "Message sent"}), 200

# === WELCOME ===
@app.route("/api/welcome")
def welcome():
    return {"message": "Welcome to Brian's portfolio!"}

# === CATCH-ALL REACT ROUTE ===
@app.route("/", defaults={"path": ""})
@app.route("/<string:path>")
@app.route("/<path:path>")
def serve_react(path):
    # Serve static files directly
    if path.startswith("static/"):
        return send_from_directory(app.static_folder, path[7:])  # remove "static/" prefix
    full_path = os.path.join(app.static_folder, path)
    if path != "" and os.path.exists(full_path):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, "index.html")


# === 404 ===
@app.errorhandler(404)
def not_found(e):
    # Only return JSON 404 for API routes
    if request.path.startswith('/api/'):
        return jsonify({"error": "Not found"}), 404
    # For all other routes, serve index.html (handled by catch-all route)
    return send_from_directory(app.static_folder, "index.html")

# === RUN APP ===
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
    logging.info(f"Server running on port {port}")