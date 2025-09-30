from app import app, db
from app.models import User, Post
import sqlalchemy as sa
import sqlalchemy.orm as so

# ✅ First, create the app instance

# ✅ Now decorators like @app.shell_context_processor will work
@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'Post': Post, 'sa': sa, 'so': so}

if __name__ == '__main__':
    app.run(debug=True, port=5079)
