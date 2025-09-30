import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    POSTS_PER_PAGE = 3
 
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'secret_ayu_sec'
    
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'ayusinh567@gmail.com'
    MAIL_PASSWORD = 'bpekfndujljzjzio'  # This is your 16-digit App Password from Google
    ADMINS = ['ayusinh567@gmail.com']


    POSTS_PER_PAGE = 3

    LANGUAGES = ['en', 'es']