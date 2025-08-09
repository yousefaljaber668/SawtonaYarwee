import os
import json
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "fallback_secret_key_for_development")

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
    episodes = load_json_data('episodes.json')
    
    # Get featured episodes (latest 3)
    featured_episodes = episodes.get('episodes', [])[:3]
    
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
    episodes_data = load_json_data('episodes.json')
    
    episodes_list = episodes_data.get('episodes', [])
    categories = episodes_data.get('categories', {})
    
    if category:
        episodes_list = [ep for ep in episodes_list if ep.get('category') == category]
    
    return render_template('episodes.html', 
                         lang=lang, 
                         content=content, 
                         episodes=episodes_list,
                         categories=categories,
                         current_category=category)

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

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
