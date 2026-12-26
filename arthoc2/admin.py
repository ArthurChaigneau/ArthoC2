from django.contrib import admin
from django.apps import apps

# Récupérer tous les modèles de l'application
app = apps.get_containing_app_config(__name__)

for model in app.get_models():
    if model not in admin.site._registry:
        admin.site.register(model)