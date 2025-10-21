#!/bin/sh

# Wait that postgres starts
sleep 5

# Create and execute script for creating the table in the database
python manage.py makemigrations vulnapp
python manage.py migrate

# Add record do the database
python manage.py shell <<EOF
from vulnapp.models import Item
if not Item.objects.filter(name='flag').exists():
    Item.objects.create(name='flag', secret=open('/flag.txt').read().strip())
EOF

# Execute CMD passed in Dockerfile
exec "$@"
