from flask import Flask, request, redirect, url_for, render_template_string
import sqlite3, os, string, random

app = Flask(__name__)
DB='instance/shortener.db'
os.makedirs('instance', exist_ok=True)

def init():
    db=sqlite3.connect(DB)
    db.execute('create table if not exists urls(id integer primary key, short text unique, target text)')
    db.commit()
    db.close()

init()

PAGE = "<form method=post>URL: <input name=url> <input type=submit value=Shorten></form>\n<ul>{% for s in urls %}<li>{{s['short']}} -> {{s['target']}}</li>{% endfor %}</ul>"

@app.route('/', methods=['GET','POST'])
def index():
    if request.method=='POST':
        url=request.form['url']
        short=''.join(random.choice(string.ascii_letters+string.digits) for _ in range(6))
        db=sqlite3.connect(DB)
        db.execute('insert into urls(short,target) values(?,?)',(short,url))
        db.commit(); db.close()
        return redirect(url_for('index'))
    db=sqlite3.connect(DB); db.row_factory = sqlite3.Row
    cur=db.execute('select short,target from urls'); urls=cur.fetchall(); db.close()
    return render_template_string(PAGE, urls=urls)

@app.route('/r/<short>')
def r(short):
    db=sqlite3.connect(DB); db.row_factory=sqlite3.Row
    cur=db.execute('select target from urls where short=?',(short,)); r=cur.fetchone(); db.close()
    if r: return redirect(r['target'])
    return 'Not found',404

if __name__=='__main__':
    app.run()
