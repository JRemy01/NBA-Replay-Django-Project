from django.db import models
from embed_video.fields import EmbedVideoField
import validators
from django.core.validators import RegexValidator
# Create model

## To connect it to the DataBase:
## Create the class model at modeels.py
## Config the setting.py DataBase line postgres
## pip install psycopg2
## Add 'models.Model' in Class name
## ADD "watch_game.apps.WatchGameConfig" at INSTALL APPS
## Pip install Pillow
## command to migrate : python3 manage.py makemigrations (it's create a migration file)
## Do Python3 manage.py migrate
## Run the server and add '/admin/' to go to the admin page
## connect (can create a username by writing 'python3 manage.py createsuperuser')
## ADD the class methods in the admin by going to the admin.py file and and import the methods and write 'admin.site.register(Game)'

#class Game():
    #img : str
 #   title : str
   # desc : str


## DataBase Class
class Game(models.Model):

    img = models.ImageField(upload_to= 'pics')
    title = models.CharField(max_length=100)
    desc = models.CharField()
    lien = models.BooleanField(default=False)
    link = models.URLField(max_length = 200)
    lien_2 = models.BooleanField(default=False)
    link_2 = models.CharField(max_length=100)
    lien_3 = models.BooleanField(default=False)
    link_3 = models.CharField(max_length=100)
    lien_4 = models.BooleanField(default=False)
    link_4 = models.CharField(max_length=100)



