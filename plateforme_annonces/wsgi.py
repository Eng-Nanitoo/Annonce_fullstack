import os
import sys

# Add your project directory to the sys.path
path = '/home/Nanito/plateforme_annonces'
if path not in sys.path:
    sys.path.append(path)

# Set the settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'plateforme_annonces.plateforme_annonces.settings'

# Activate virtualenv
activate_this = '/home/Nanito/venv/bin/activate_this.py'
with open(activate_this) as file_:
    exec(file_.read(), dict(__file__=activate_this))

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
