set -o errexit 

#Install dependencies
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --no-input

# Makemigrations and Migrate 
python manage.py makemigrations
python manage.py migrate 
