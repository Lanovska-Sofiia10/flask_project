from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, FileField, SubmitField, SelectField
from wtforms.validators import InputRequired, Length

class AdminForm(FlaskForm):
    name = StringField("Ім'я", validators=[InputRequired(), Length(max=100)])
    username = StringField("Логін", validators=[InputRequired(), Length(min=3, max=30)])
    email = StringField("Пошта", validators=[InputRequired(), Length(max=120)])
    password = StringField("Пароль", validators=[InputRequired(), Length(min=3, max=100)])
    is_superadmin = SelectField("Статус", choices=[("False", "Адмін"), ("True", "Супер Адмін")])
    submit = SubmitField("Зберегти")


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[InputRequired(), Length(min=3, max=30)])
    password = StringField("Password", validators=[InputRequired(), Length(min=3, max=100)])
    submit = SubmitField("Увійти")

class ProductForm(FlaskForm):
    name = StringField("Назва", validators=[InputRequired(), Length(max=100)], render_kw={"class": "text_blob"})
    desc = TextAreaField("Опис", validators=[InputRequired()], render_kw={"class": "text_blob"})
    img_file = FileField("Зображення", render_kw={"class": "text_blob"})
    submit = SubmitField("Зберегти")

class CarouselForm(FlaskForm):
    title = StringField("Заголовок", validators=[InputRequired(), Length(max=100)], render_kw={"class":"text_blob"})
    desc = TextAreaField("Опис", validators=[InputRequired()], render_kw={"class":"text_blob"})
    img_file = FileField("Зображення", render_kw={"class":"text_blob"})
    text_position = SelectField("Позиція тексту", choices=[("left","Ліво"),("center","Центр"),("right","Право")])
    button_text = StringField("Текст кнопки", render_kw={"class":"text_blob"})
    button_link = StringField("Посилання кнопки", render_kw={"class":"text_blob"})
    submit = SubmitField("Зберегти")
