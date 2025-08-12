# Sawtona Yarwee (صوتنا يروي) - School Podcast Platform

## Overview

Sawtona Yarwee is a bilingual (Arabic/English) web platform for Muawiyah bin Abi Sufyan Secondary School's educational podcast initiative. The platform showcases podcast episodes categorized by educational topics, features team information, and provides audio streaming capabilities. It serves as both a content management system and a public-facing website for the school's creative media initiative aimed at developing student communication skills.

## User Preferences

Preferred communication style: Simple, everyday language.

## Recent Changes (August 2025)

### Documentation and User Support
- Created comprehensive documentation in Arabic and English
- Added admin guides covering complete platform management
- Created user guides for navigating and using the platform
- Documentation excludes sensitive credentials for security

### Security and UI Improvements
- Enhanced admin security by removing help text hints from login page
- Made both logos (podcast and school) clickable, linking to home page
- Strengthened production admin password with complex character requirements
- Updated authentication system with secure production credentials for deployment

### Admin Panel Implementation
- Implemented complete admin panel for podcast episode management
- Added PostgreSQL database with proper models (Admin, Episode, Category)
- Created admin authentication system with Flask-Login
- Built comprehensive episode management (add, edit, delete, publish)
- Added cover image upload functionality with file validation
- Implemented category management system
- Created bilingual admin interface with Jordan flag color theme
- Set up default admin user (admin/admin123) and initial categories

### Multimedia Content Support
- Enhanced episode system to support multiple media types: audio, video, YouTube, Facebook
- Added embedded video players for direct viewing without platform navigation
- Created multimedia player component with responsive design
- Updated admin forms with media type selection and validation
- Added sample episodes showcasing different media types
- Implemented proper embed URL conversion for external platforms

### Previous Changes (January 2025)
- Fixed logo positioning: School logo on right, Sawtona Yarwee logo on left as specified in requirements
- Added proper logo assets from attached files to static/images directory
- Removed Parents Corner section from contact page as requested
- Created default SVG episode cover with project branding
- Corrected header layout for both Arabic RTL and English LTR directions
- Enhanced navbar styling with proper RTL alignment for Arabic

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Flask for server-side rendering
- **UI Framework**: Bootstrap 5 with custom CSS styling
- **Internationalization**: Bilingual support (Arabic RTL/English LTR) with session-based language switching
- **Audio Player**: Custom JavaScript audio player with play/pause, progress bar, and time controls
- **Responsive Design**: Mobile-first approach with Bootstrap grid system

### Backend Architecture
- **Web Framework**: Flask (Python) as the primary web application framework
- **Session Management**: Flask sessions for language preference storage
- **Data Layer**: JSON file-based data storage for content, episodes, and team information
- **File Structure**: Modular template inheritance with base template and specialized pages

### Data Storage Solutions
- **Database**: PostgreSQL with SQLAlchemy ORM for episode and category management
  - `Admin` table: Admin user authentication and management
  - `Episode` table: Podcast episodes with bilingual content, metadata, and publishing status
  - `Category` table: Episode categories with bilingual names and descriptions
- **Content Management**: Hybrid approach combining database and JSON files
  - `content.json`: Static site content and navigation text in both languages
  - `team.json`: Team member information and roles (static)
  - Database: Dynamic episode and category management
- **File Storage**: 
  - Static assets in traditional file system (`/static/css`, `/static/images`)
  - Uploaded cover images in `/static/uploads` with timestamped filenames
  - Maximum upload size: 16MB for cover images

### Authentication and Authorization
- **Admin System**: Flask-Login based authentication for podcast management
  - Production admin account: username `sawtona_admin`, secure password for deployment
  - Development admin account: username `admin`, password `admin123`
  - Additional user account: username `user`, password `user123`
  - Session-based authentication with login requirements for admin routes
  - Protected admin panel at `/admin/*` routes
  - Removed security hints from login page to prevent unauthorized access
- **Public Access**: No authentication required for public podcast viewing
- **Session Management**: Flask sessions for both language preferences and admin authentication

## External Dependencies

### Frontend Dependencies
- **Bootstrap 5**: CSS framework for responsive design and UI components
- **Font Awesome 6**: Icon library for interface elements and social media icons
- **Google Fonts**: Typography using Cairo (Arabic) and Roboto (English) fonts

### Backend Dependencies
- **Flask**: Core web framework for routing and template rendering
- **Python Standard Library**: JSON handling, file operations, and environment variable access

### Media and Assets
- **Placeholder Images**: via.placeholder.com for default episode covers and team photos
- **Audio Hosting**: External audio file URLs (currently using placeholder/demo audio)
- **Static File Serving**: Flask's built-in static file serving for local assets

### Development and Deployment
- **Environment Configuration**: Environment variable support for session secrets
- **Development Server**: Flask's built-in development server
- **No External Databases**: Self-contained application with file-based data storage