from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Length, Email
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
app.secret_key = "abc"

# wer have this because I installed bootstrap via the shell, e.g. "FULL_PATH_TO_YOUR_PYTHON.exe" -m pip install bootstrap-flask
bootstrap = Bootstrap5(app)

class LoginForm(FlaskForm):
    # The validators parameter accepts a List of validator Objects.
    # DataRequired makes the two fields required fields, so the user must type something, otherwise an error will be generated.
    email = StringField(label="Email", validators=[DataRequired(), Email()])
    password = PasswordField(label="Password", validators=[DataRequired(), Length(min=8)])
    submit = SubmitField(label="Log In")

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        if form.email.data=="admin@email.com" and form.password.data=="12345678":
            return render_template("success.html")
        else:
            return render_template("denied.html")

    return render_template("login.html", form=form)

if __name__ == '__main__':
    app.run(debug=True)
