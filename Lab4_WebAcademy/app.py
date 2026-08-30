from flask import Flask,render_template,request,redirect,url_for,session
import sqlite3
app=Flask(__name__); app.secret_key="lab4-secret"; DB="lab4.db"; FLAG="FLAG{stored_xss_admin_review}"
USERS={"alice":{"username":"alice","password":"Alice2025!","name":"Alice Johnson","role":"Employee"},"admin":{"username":"admin","password":"Admin2025!","name":"Security Administrator","role":"Administrator"}}
def init_db():
 c=sqlite3.connect(DB);x=c.cursor();x.execute("DROP TABLE IF EXISTS comments");x.execute("CREATE TABLE comments(id INTEGER PRIMARY KEY AUTOINCREMENT,author TEXT,body TEXT)");x.execute("INSERT INTO comments(author,body) VALUES(?,?)",("admin","Welcome to the security announcements board."));c.commit();c.close()
@app.context_processor
def ctx(): return {"current":USERS.get(session.get("username"))}
@app.route("/")
def index(): return render_template("index.html")
@app.route("/login",methods=["GET","POST"])
def login():
 e=None
 if request.method=="POST":
  u=request.form.get("username","").lower().strip();p=request.form.get("password","")
  if u in USERS and USERS[u]["password"]==p: session["username"]=u;return redirect("/board")
  e="Invalid credentials."
 return render_template("login.html",error=e)
@app.route("/board")
def board():
 if "username" not in session:return redirect("/login")
 c=sqlite3.connect(DB);rows=c.execute("SELECT id,author,body FROM comments ORDER BY id DESC").fetchall();c.close()
 return render_template("board.html",comments=rows)
@app.route("/comment",methods=["POST"])
def comment():
 if "username" not in session:return "Authentication required",401
 body=request.form.get("body","")
 if len(body)>500:return "Comment too long",400
 c=sqlite3.connect(DB);c.execute("INSERT INTO comments(author,body) VALUES(?,?)",(session["username"],body));c.commit();c.close();return redirect("/board")
@app.route("/admin/review")
def review():
 if session.get("username")!="admin":return "Forbidden",403
 c=sqlite3.connect(DB);rows=c.execute("SELECT id,author,body FROM comments ORDER BY id").fetchall();c.close()
 return render_template("admin_review.html",comments=rows,flag=FLAG)
@app.route("/logout")
def logout():session.clear();return redirect("/")
if __name__=="__main__":init_db();app.run(host="127.0.0.1",port=5000,debug=False)
