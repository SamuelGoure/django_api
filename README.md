# Mini-projet Django / Django REST Framework (DRF)

## 1. Prérequis

- Python 3.11 ou supérieur  
- pip (ou pip3)  
- Virtualenv recommandé  
- macOS / Linux / Windows

---

## 2. Installation du projet

1. Cloner le projet :

```bash
git clone https://github.com/SamuelGoure/projet-django.git
cd projet-django

python3 -m venv .venv
source .venv/bin/activate   # macOS / Linux
# ou
.venv\Scripts\activate      # Windows

pip install -r requirements.txt

DEBUG=True
SECRET_KEY="jFD1q5h3OFn3JSUCb5jdXqchhnOmXMOWDCkxNtODThKMnbpJdbvhAy9Bi6IW9L4aJBY"
ALLOWED_HOSTS=localhost,127.0.0.1


python manage.py migrate

python manage.py createsuperuser
# Suivez les instructions pour username et mot de passe

python manage.py runserver

projet-django/
├─ core/
│  ├─ models.py          # Modèles Product et Category
│  ├─ serializers.py     # DRF Serializers
│  ├─ views.py           # CRUD + health + home
│  ├─ urls.py            # Route API
├─ config/
│  ├─ settings.py        # Paramètres Django + DRF + pagination
│  ├─ urls.py            # URL globale avec redirection /
├─ manage.py
├─ .env
├─ requirements.txt


URL	Méthode	Description
/	GET	Redirige vers /api/products/
/api/products/	GET	Liste produits (pagination)
/api/products/	POST	Créer un produit
/api/products/<id>/	PUT	Mettre à jour un produit
/api/products/<id>/	DELETE	Supprimer un produit
/api/categories/	GET	Liste catégories (pagination)
/api/categories/	POST	Créer une catégorie
/api/categories/<id>/	PUT	Mettre à jour une catégorie
/api/categories/<id>/	DELETE	Supprimer une catégorie
/api/health/	GET	Vérifie que le serveur fonctionne
/admin/	GET	Interface admin Django


Test de fonctionnement
Accéder à http://127.0.0.1:8000/ → tu seras redirigé vers /api/products/.
Vérifier que la pagination fonctionne après avoir créé plus de 5 produits.
Tester tous les endpoints CRUD pour Products et Categories via Postman ou navigateur.
Vérifier /api/health/ pour s’assurer que le serveur est actif.

