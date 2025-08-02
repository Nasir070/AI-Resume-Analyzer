
from flask import Flask, render_template, redirect, url_for, flash, request
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from login_form import LoginForm
from forms import ResumeForm
from resume_parser import parse_resume
from scorings import score_resume
from ai_feedback import generate_comprehensive_feedback

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Dummy user store for demonstration
users = {'user': {'password': 'user123'}}

class User(UserMixin):
    def __init__(self, id):
        self.id = id

@login_manager.user_loader
def load_user(user_id):
    if user_id in users:
        return User(user_id)
    return None

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        if username in users and users[username]['password'] == password:
            user = User(username)
            login_user(user)
            flash('Logged in successfully!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('home'))
        else:
            flash('Invalid username or password', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route("/", methods=["GET", "POST"])
@login_required
def home():
    form = ResumeForm()
    if form.validate_on_submit():
        resume_file = form.resume.data
        jd_text = form.job_description.data
        resume_entities = parse_resume(resume_file)
        jd_entities = parse_resume(jd_text, is_jd=True)
        results = score_resume(resume_entities, jd_entities)
        ai_feedback = generate_comprehensive_feedback(resume_entities, jd_entities, results)
        return render_template("results.html", results=results, ai_feedback=ai_feedback)
    return render_template("index.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
