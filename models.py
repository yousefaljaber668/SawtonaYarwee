from datetime import datetime
import os
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

class Admin(UserMixin, db.Model):
    """Admin user model for managing the podcast platform"""
    __tablename__ = 'admins'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<Admin {self.username}>'

class Episode(db.Model):
    """Podcast episode model supporting audio, video, and external content"""
    __tablename__ = 'episodes'
    
    id = db.Column(db.Integer, primary_key=True)
    title_ar = db.Column(db.String(200), nullable=False)
    title_en = db.Column(db.String(200), nullable=False)
    description_ar = db.Column(db.Text, nullable=False)
    description_en = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    media_url = db.Column(db.String(500), nullable=False)  # URL to audio/video/external content
    media_type = db.Column(db.String(20), default='audio')  # 'audio', 'video', 'youtube', 'facebook'
    cover_image = db.Column(db.String(500))  # Path to uploaded cover image
    duration = db.Column(db.String(10))  # Format: "MM:SS"
    publish_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_published = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert episode to dictionary format for JSON compatibility"""
        return {
            'id': self.id,
            'title': {
                'ar': self.title_ar,
                'en': self.title_en
            },
            'description': {
                'ar': self.description_ar,
                'en': self.description_en
            },
            'category': self.category,
            'media_url': self.media_url,
            'media_type': self.media_type,
            'embed_url': self.get_embed_url(),
            'cover_image': self.cover_image or '/static/images/default-episode-cover.svg',
            'duration': self.duration,
            'publish_date': self.publish_date.strftime('%Y-%m-%d') if self.publish_date else None,
            'is_published': self.is_published
        }
    
    def get_embed_url(self):
        """Convert external URLs to embeddable format"""
        if self.media_type == 'youtube':
            # Convert YouTube watch URL to embed URL
            if 'youtube.com/watch?v=' in self.media_url:
                video_id = self.media_url.split('watch?v=')[1].split('&')[0]
                return f'https://www.youtube.com/embed/{video_id}'
            elif 'youtu.be/' in self.media_url:
                video_id = self.media_url.split('youtu.be/')[1].split('?')[0]
                return f'https://www.youtube.com/embed/{video_id}'
        elif self.media_type == 'facebook':
            # Convert Facebook video URL to embed URL
            if 'facebook.com' in self.media_url:
                import urllib.parse
                encoded_url = urllib.parse.quote(self.media_url, safe='')
                return f'https://www.facebook.com/plugins/video.php?href={encoded_url}&show_text=false&width=560&height=315&appId'
        
        return self.media_url
    
    def __repr__(self):
        return f'<Episode {self.title_en}>'

class Category(db.Model):
    """Category model for podcast episodes"""
    __tablename__ = 'categories'
    
    id = db.Column(db.Integer, primary_key=True)
    name_ar = db.Column(db.String(100), nullable=False)
    name_en = db.Column(db.String(100), nullable=False)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    description_ar = db.Column(db.Text)
    description_en = db.Column(db.Text)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert category to dictionary format"""
        return {
            'id': self.id,
            'name': {
                'ar': self.name_ar,
                'en': self.name_en
            },
            'description': {
                'ar': self.description_ar,
                'en': self.description_en
            },
            'slug': self.slug,
            'is_active': self.is_active
        }
    
    def __repr__(self):
        return f'<Category {self.name_en}>'