# Sawtona Yarwee (صوتنا يروي) - School Podcast Platform

## Overview

Sawtona Yarwee is a bilingual (Arabic/English) web platform for Muawiyah bin Abi Sufyan Secondary School's educational podcast initiative. The platform showcases podcast episodes categorized by educational topics, features team information, and provides audio streaming capabilities. It serves as both a content management system and a public-facing website for the school's creative media initiative aimed at developing student communication skills.

## User Preferences

Preferred communication style: Simple, everyday language.

## Recent Changes (January 2025)

- Fixed logo positioning: School logo on right, Sawtona Yarwee logo on left as specified in requirements
- Added proper logo assets from attached files to static/images directory
- Removed Parents Corner section from contact page as requested
- Created default SVG episode cover with project branding
- Corrected header layout for both Arabic RTL and English LTR directions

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
- **Content Management**: JSON files stored in `/data` directory
  - `content.json`: Site content and navigation text in both languages
  - `episodes.json`: Podcast episodes with metadata, categories, and multilingual content
  - `team.json`: Team member information and roles
- **Static Assets**: Traditional file system storage for CSS, JavaScript, and images
- **No Database**: Simple file-based approach suitable for relatively static content

### Authentication and Authorization
- **Current State**: No authentication system implemented
- **Session Management**: Basic Flask sessions for language preferences only
- **Access Control**: No user management or content restrictions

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