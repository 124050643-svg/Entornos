from flask import Flask
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev')
debug = os.environ.get('DEBUG', 'False').lower() in ('1', 'true', 'yes')


@app.route('/')
def index():
    team = os.environ.get('TEAM_NAME', 'Equipo')
    return f"Hola desde {team}! Debug={debug}"


if __name__ == '__main__':
    app.run(debug=debug)
