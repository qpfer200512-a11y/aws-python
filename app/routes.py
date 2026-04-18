from app import app
from flask import render_template
from app.controllers.developer_controller import get_developer

@app.route('/')
def index():
    developer = get_developer()
    return render_template('index.html', developer=developer)