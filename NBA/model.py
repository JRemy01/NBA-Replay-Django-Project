#from django .db import models

# Create model

## To connect it to the DataBase:
## Config the setting.py DataBase line
## pip install psycopg2
## Add 'models.Model' in Class name
## command to migrate : python3 manage.py makemigrations (it's create a migration file)

#class Game():
 #   img : str
 #   title : str
 #   desc : str


## DataBase Class
#class Game(models.Model):

  #  img = models.ImageField(upload_to= 'images')
 #   title = models.CharField(max_length=100)
 #   desc = models.CharField()