import os
import json
from datetime import datetime
from flask import Flask, render_template, request, session, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
from werkzeug.middleware.proxy_fix import ProxyFix
from models import db, Admin, Episode, Category
import logging

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "fallback_secret_key_for_development")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///sawtonayarwee.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    'pool_pre_ping': True,
    "pool_recycle": 300,
}

# File upload configuration
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'svg'}

# Initialize extensions
db.init_app(app)
login_manager = LoginManager(app)
login_manager.login_view = 'admin_login'
login_manager.login_message = 'Please log in to access the admin panel.'

@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Create tables and default admin user
with app.app_context():
    db.create_all()
    
    # Create default admin users if none exist
    if not Admin.query.first():
        # Development admin user
        default_admin = Admin(
            username='admin',
            email='admin@sawtona-yarwee.com'
        )
        default_admin.set_password('admin123')
        db.session.add(default_admin)
        
        # Production admin user with secure credentials
        production_admin = Admin(
            username='sawtona_admin',
            email='admin@muawiyah-school.edu.jo'
        )
        production_admin.set_password('Muw@yiy4hSch00l2025!#$%^&')
        db.session.add(production_admin)
        
        # Additional user account
        user_account = Admin(
            username='user',
            email='user@sawtona-yarwee.com'
        )
        user_account.set_password('user123')
        db.session.add(user_account)
        
        db.session.commit()
        logging.info("Created admin users:")
        logging.info("Development: admin / admin123")
        logging.info("Production: sawtona_admin / [SECURE_PASSWORD]")
        logging.info("User: user / user123")
    
    # Create initial categories if none exist
    if not Category.query.first():
        initial_categories = [
            {
                'name_en': 'Educational Content',
                'name_ar': 'المحتوى التعليمي',
                'slug': 'educational-content',
                'description_en': 'Educational episodes covering various academic topics',
                'description_ar': 'حلقات تعليمية تغطي مواضيع أكاديمية متنوعة'
            },
            {
                'name_en': 'Science & Technology',
                'name_ar': 'العلوم والتكنولوجيا',
                'slug': 'science-technology',
                'description_en': 'Episodes about scientific discoveries and technological innovations',
                'description_ar': 'حلقات عن الاكتشافات العلمية والابتكارات التكنولوجية'
            },
            {
                'name_en': 'Literature & Arts',
                'name_ar': 'الأدب والفنون',
                'slug': 'literature-arts',
                'description_en': 'Discussions about literature, poetry, and various art forms',
                'description_ar': 'مناقشات حول الأدب والشعر وأشكال الفن المختلفة'
            },
            {
                'name_en': 'Student Projects',
                'name_ar': 'مشاريع الطلاب',
                'slug': 'student-projects',
                'description_en': 'Showcasing creative projects and achievements by students',
                'description_ar': 'عرض المشاريع الإبداعية وإنجازات الطلاب'
            },
            {
                'name_en': 'School Events',
                'name_ar': 'فعاليات المدرسة',
                'slug': 'school-events',
                'description_en': 'Coverage of school activities, events, and celebrations',
                'description_ar': 'تغطية أنشطة وفعاليات واحتفالات المدرسة'
            }
        ]
        
        for cat_data in initial_categories:
            category = Category(**cat_data, is_active=True)
            db.session.add(category)
        
        db.session.commit()
        logging.info("Created initial categories")

# Load data from JSON files
def load_json_data(filename):
    try:
        with open(f'data/{filename}', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

@app.route('/')
def index():
    lang = session.get('language', 'ar')
    content = load_json_data('content.json')
    
    # Get featured episodes from database (latest 4 published)
    featured_episodes = Episode.query.filter_by(is_published=True)\
                                   .order_by(Episode.publish_date.desc())\
                                   .limit(4).all()
    
    # Convert to dict format for template compatibility
    featured_episodes = [ep.to_dict() for ep in featured_episodes]
    
    return render_template('index.html', 
                         lang=lang, 
                         content=content, 
                         featured_episodes=featured_episodes)

@app.route('/about')
def about():
    lang = session.get('language', 'ar')
    content = load_json_data('content.json')
    team = load_json_data('team.json')
    
    return render_template('about.html', 
                         lang=lang, 
                         content=content, 
                         team=team)

@app.route('/episodes')
@app.route('/episodes/<category>')
def episodes(category=None):
    lang = session.get('language', 'ar')
    content = load_json_data('content.json')
    
    # Get episodes from database
    episodes_query = Episode.query.filter_by(is_published=True)
    if category:
        episodes_query = episodes_query.filter_by(category=category)
    
    episodes_list = episodes_query.order_by(Episode.publish_date.desc()).all()
    episodes_list = [ep.to_dict() for ep in episodes_list]
    
    # Get categories from database
    categories_data = Category.query.filter_by(is_active=True).all()
    categories = {cat.slug: cat.to_dict() for cat in categories_data}
    
    return render_template('episodes.html', 
                         lang=lang, 
                         content=content, 
                         episodes=episodes_list,
                         categories=categories,
                         current_category=category)

@app.route('/episode/<int:episode_id>')
def episode_detail(episode_id):
    """Individual episode detail page"""
    lang = session.get('language', 'ar')
    content = load_json_data('content.json')
    
    # Get episode from database
    episode = Episode.query.filter_by(id=episode_id, is_published=True).first()
    if not episode:
        flash('Episode not found', 'error')
        return redirect(url_for('episodes'))
    
    episode_data = episode.to_dict()
    
    # Get categories from database
    categories_data = Category.query.filter_by(is_active=True).all()
    categories = {cat.slug: cat.to_dict() for cat in categories_data}
    
    return render_template('episode_detail.html',
                         lang=lang,
                         content=content,
                         episode=episode_data,
                         categories=categories)

@app.route('/contact')
def contact():
    lang = session.get('language', 'ar')
    content = load_json_data('content.json')
    
    return render_template('contact.html', 
                         lang=lang, 
                         content=content)

@app.route('/set_language/<language>')
def set_language(language):
    if language in ['ar', 'en']:
        session['language'] = language
    return redirect(request.referrer or url_for('index'))

# ============= ADMIN ROUTES =============

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        admin = Admin.query.filter_by(username=username).first()
        if admin and admin.check_password(password):
            login_user(admin)
            next_page = request.args.get('next')
            flash('Login successful!', 'success')
            return redirect(next_page) if next_page else redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password.', 'error')
    
    return render_template('admin/login.html')

@app.route('/admin/logout')
@login_required
def admin_logout():
    logout_user()
    flash('Logged out successfully.', 'success')
    return redirect(url_for('admin_login'))

@app.route('/admin')
@login_required
def admin_dashboard():
    total_episodes = Episode.query.count()
    published_episodes = Episode.query.filter_by(is_published=True).count()
    total_categories = Category.query.count()
    recent_episodes = Episode.query.order_by(Episode.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html',
                         total_episodes=total_episodes,
                         published_episodes=published_episodes,
                         total_categories=total_categories,
                         recent_episodes=recent_episodes)

@app.route('/admin/episodes')
@login_required
def admin_episodes():
    episodes = Episode.query.order_by(Episode.created_at.desc()).all()
    return render_template('admin/episodes.html', episodes=episodes)

@app.route('/admin/episodes/new', methods=['GET', 'POST'])
@login_required
def admin_new_episode():
    if request.method == 'POST':
        # Handle file upload
        cover_image_path = None
        if 'cover_image' in request.files:
            file = request.files['cover_image']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Add timestamp to prevent filename conflicts
                import time
                timestamp = str(int(time.time()))
                name, ext = os.path.splitext(filename)
                filename = f"{name}_{timestamp}{ext}"
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(file_path)
                cover_image_path = f"/static/uploads/{filename}"
        
        # Create new episode
        episode = Episode(
            title_ar=request.form.get('title_ar'),
            title_en=request.form.get('title_en'),
            description_ar=request.form.get('description_ar'),
            description_en=request.form.get('description_en'),
            category=request.form.get('category'),
            media_url=request.form.get('media_url'),
            media_type=request.form.get('media_type', 'audio'),
            duration=request.form.get('duration'),
            cover_image=cover_image_path,
            is_published=request.form.get('is_published') == 'on'
        )
        
        db.session.add(episode)
        db.session.commit()
        flash('Episode created successfully!', 'success')
        return redirect(url_for('admin_episodes'))
    
    categories = Category.query.filter_by(is_active=True).all()
    return render_template('admin/episode_form.html', episode=None, categories=categories)

@app.route('/admin/episodes/<int:episode_id>/edit', methods=['GET', 'POST'])
@login_required
def admin_edit_episode(episode_id):
    episode = Episode.query.get_or_404(episode_id)
    
    if request.method == 'POST':
        # Handle file upload
        if 'cover_image' in request.files:
            file = request.files['cover_image']
            if file and file.filename != '' and allowed_file(file.filename):
                # Delete old file if exists
                if episode.cover_image and episode.cover_image.startswith('/static/uploads/'):
                    old_file_path = episode.cover_image.replace('/static/', 'static/')
                    if os.path.exists(old_file_path):
                        os.remove(old_file_path)
                
                filename = secure_filename(file.filename)
                import time
                timestamp = str(int(time.time()))
                name, ext = os.path.splitext(filename)
                filename = f"{name}_{timestamp}{ext}"
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(file_path)
                episode.cover_image = f"/static/uploads/{filename}"
        
        # Update episode
        episode.title_ar = request.form.get('title_ar')
        episode.title_en = request.form.get('title_en')
        episode.description_ar = request.form.get('description_ar')
        episode.description_en = request.form.get('description_en')
        episode.category = request.form.get('category')
        episode.media_url = request.form.get('media_url')
        episode.media_type = request.form.get('media_type', 'audio')
        episode.duration = request.form.get('duration')
        episode.is_published = request.form.get('is_published') == 'on'
        episode.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Episode updated successfully!', 'success')
        return redirect(url_for('admin_episodes'))
    
    categories = Category.query.filter_by(is_active=True).all()
    return render_template('admin/episode_form.html', episode=episode, categories=categories)

@app.route('/admin/episodes/<int:episode_id>/delete', methods=['POST'])
@login_required
def admin_delete_episode(episode_id):
    episode = Episode.query.get_or_404(episode_id)
    
    # Delete cover image file if exists
    if episode.cover_image and episode.cover_image.startswith('/static/uploads/'):
        file_path = episode.cover_image.replace('/static/', 'static/')
        if os.path.exists(file_path):
            os.remove(file_path)
    
    db.session.delete(episode)
    db.session.commit()
    flash('Episode deleted successfully!', 'success')
    return redirect(url_for('admin_episodes'))

@app.route('/admin/categories')
@login_required
def admin_categories():
    categories = Category.query.order_by(Category.created_at.desc()).all()
    return render_template('admin/categories.html', categories=categories)

@app.route('/admin/categories/new', methods=['GET', 'POST'])
@login_required
def admin_new_category():
    if request.method == 'POST':
        category = Category(
            name_ar=request.form.get('name_ar'),
            name_en=request.form.get('name_en'),
            slug=request.form.get('slug'),
            description_ar=request.form.get('description_ar'),
            description_en=request.form.get('description_en'),
            is_active=request.form.get('is_active') == 'on'
        )
        
        db.session.add(category)
        db.session.commit()
        flash('Category created successfully!', 'success')
        return redirect(url_for('admin_categories'))
    
    return render_template('admin/category_form.html', category=None)

@app.route('/admin/categories/<int:category_id>/edit', methods=['GET', 'POST'])
@login_required
def admin_edit_category(category_id):
    category = Category.query.get_or_404(category_id)
    
    if request.method == 'POST':
        category.name_ar = request.form.get('name_ar')
        category.name_en = request.form.get('name_en')
        category.slug = request.form.get('slug')
        category.description_ar = request.form.get('description_ar')
        category.description_en = request.form.get('description_en')
        category.is_active = request.form.get('is_active') == 'on'
        
        db.session.commit()
        flash('Category updated successfully!', 'success')
        return redirect(url_for('admin_categories'))
    
    return render_template('admin/category_form.html', category=category)

@app.route('/admin/categories/<int:category_id>/delete', methods=['POST'])
@login_required
def admin_delete_category(category_id):
    category = Category.query.get_or_404(category_id)
    db.session.delete(category)
    db.session.commit()
    flash('Category deleted successfully!', 'success')
    return redirect(url_for('admin_categories'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
