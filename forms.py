from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import TextAreaField, SubmitField

class ResumeForm(FlaskForm):
    resume = FileField('Upload Resume', validators=[
        FileRequired(), FileAllowed(['pdf', 'docx'], 'PDF and DOCX only!')
    ])
    job_description = TextAreaField('Job Description')
    submit = SubmitField('Analyze')

