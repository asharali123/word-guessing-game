from flask_wtf import FlaskForm
from wtforms import PasswordField, SubmitField
from wtforms.validators import DataRequired

class data_Form(FlaskForm):
    password=PasswordField("Enter Word", validators=[DataRequired()])
    submit=SubmitField("submit")