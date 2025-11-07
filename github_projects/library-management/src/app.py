from flask import Flask, request, redirect, url_for, render_template_string, session, g
import sqlite3, os

app = Flask(__name__)
app.secret_key = 'devsecret'
DB = 'instance/library.db'
os.makedirs('instance', exist_ok=True)

def get_db():
    if not hasattr(g, '_db'):
        g._db = sqlite3.connect(DB)
        g._db.row_factory = sqlite3.Row
    return g._db

def init_db():
    db = sqlite3.connect(DB)
    db.execute('create table if not exists users(id integer primary key, username text unique, password text)')
    db.execute('create table if not exists books(id integer primary key, title text, author text, available integer)')
    try:
        db.execute("insert into users(username,password) values('admin','password123')")
    except:
        pass
    db.commit()
    db.close()

init_db()

LOGIN = "<form method=post>\nUsername: <input name=username>\nPassword: <input name=password type=password>\n<input type=submit value=Login>\n</form>"

HOME = "{% if session.get('user') %}Logged in as {{session.get('user')}}<br>\n<a href='/add'>Add Book</a> | <a href='/logout'>Logout</a><br><br>\n<ul>{% for b in books %}<li>{{b['title']}} by {{b['author']}} ({{'Yes' if b['available'] else 'No'}})</li>{% endfor %}</ul>\n{% else %}" + LOGIN + "{% endif %}"

@app.route('/', methods=['GET','POST'])
def index():
    if request.method=='POST':
        u=request.form['username']; p=request.form['password']
        db=get_db(); cur=db.execute('select * from users where username=? and password=?',(u,p)); r=cur.fetchone()
        if r:
            session['user']=u
            return redirect(url_for('index'))
    db=get_db(); cur=db.execute('select * from books'); books=cur.fetchall()
    return render_template_string(HOME, books=books)

@app.route('/add', methods=['GET','POST'])
def add():
    if not session.get('user'): return redirect(url_for('index'))
    if request.method=='POST':
        t=request.form['title']; a=request.form['author']
        db=get_db(); db.execute('insert into books(title,author,available) values(?,?,1)',(t,a)); db.commit()
        return redirect(url_for('index'))
    return "<form method=post>Title: <input name=title> Author: <input name=author> <input type=submit></form>"

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('index'))

if __name__=='__main__':
    app.run()
