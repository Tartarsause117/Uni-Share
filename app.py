import os 
from flask import Flask, request, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

uploads_folder = 'uploads'
app.config['uploads_folder'] = uploads_folder
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
