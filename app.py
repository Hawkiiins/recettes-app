import os, sqlite3
from flask import Flask, render_template, request, redirect, url_for, abort

def create_app(database=None):
    app = Flask(__name__)
    app.config['DATABASE'] = database or os.getenv('DATABASE', 'recipes.db')
    def db():
        con = sqlite3.connect(app.config['DATABASE'])
        con.row_factory = sqlite3.Row
        return con
    with db() as con:
        con.execute('CREATE TABLE IF NOT EXISTS recipes (id INTEGER PRIMARY KEY, title TEXT NOT NULL, ingredients TEXT NOT NULL, instructions TEXT NOT NULL)')
    @app.get('/')
    def index():
        q = request.args.get('q', '')
        with db() as con:
            recipes = con.execute('SELECT * FROM recipes WHERE title LIKE ? ORDER BY id DESC', ('%'+q+'%',)).fetchall()
        return render_template('index.html', recipes=recipes, q=q)
    @app.route('/add', methods=['GET','POST'])
    def add():
        if request.method == 'POST':
            values = [request.form.get(k,'').strip() for k in ('title','ingredients','instructions')]
            if any(not v or len(v)>limit for v,limit in zip(values,(120,5000,10000))):
                abort(400)
            with db() as con:
                con.execute('INSERT INTO recipes(title,ingredients,instructions) VALUES (?,?,?)', values)
            return redirect(url_for('index'))
        return render_template('add.html')
    @app.get('/recipe/<int:id>')
    def recipe(id):
        with db() as con:
            item = con.execute('SELECT * FROM recipes WHERE id=?',(id,)).fetchone()
        if item is None: abort(404)
        return render_template('recipe.html', recipe=item)
    @app.get('/health')
    def health():
        with db() as con: con.execute('SELECT 1 FROM recipes LIMIT 1').fetchall()
        return {'status':'ok'}
    return app

if __name__ == '__main__':
    create_app().run(host="0.0.0.0", port=5000)
