import os
import secrets

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///flaskdb.sqlite'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # SECRET_KEY fija: se genera una vez y se guarda en variable de entorno,
    # o se usa un valor fijo para desarrollo. Cambiarla en cada request rompe las sesiones.
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-cambia-esto-en-produccion'

# Comandos para descargar e instalar todas las librerias offline  
# python -m pip download -r requirements.txt -d librerias
# pip install --no-index --find-links=librerias -r requirements.txt
