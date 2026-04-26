# NBA Replay Django Project

This project is a Django-based web application for browsing, watching, and managing NBA game replays and statistics. It features a custom database model for games, media management, and a modern, styled frontend.

## Features
- Browse NBA game replays with images, titles, and descriptions
- Watch embedded videos for each game
- Paginated and styled game lists
- NBA statistics table (data fetched from NBA API)
- Admin interface for managing games
- Responsive and modern UI with custom CSS

## Project Structure
```
NBA/                  # Django project settings and core config
  ├── __init__.py
  ├── asgi.py
  ├── model.py        # (legacy, not used)
  ├── settings.py
  ├── urls.py
  ├── wsgi.py
manage.py             # Django management script
watch_game/           # Main app for NBA games
  ├── admin.py        # Registers Game model in admin
  ├── apps.py
  ├── models.py       # Game model definition
  ├── tests.py
  ├── urls.py         # App URL patterns
  ├── views.py        # Main logic for pages
  └── migrations/     # Database migrations
static/               # CSS and images
  ├── design.css
  ├── replay.css
  ├── watch.css
  └── images/
media/                # Uploaded images (game posters)
templates/            # HTML templates
  ├── homepage.html
  ├── Replay.html
  ├── Replay_1.html
  ├── video_page.html
  └── dataframe.html
```

## Setup Instructions
1. **Clone the repository**
2. **Install dependencies**
   - Python 3.10+
   - Django 5.1+
   - `pip install django pandas numpy requests validators pillow django-embed-video`
3. **Database setup**
   - By default uses SQLite (`db.sqlite3`)
   - Run migrations:
     ```bash
     python manage.py makemigrations
     python manage.py migrate
     ```
4. **Create a superuser** (for admin access):
   ```bash
   python manage.py createsuperuser
   ```
5. **Run the development server**
   ```bash
   python manage.py runserver
   ```
6. **Access the app**
   - Home: [http://localhost:8000/](http://localhost:8000/)
   - Admin: [http://localhost:8000/admin/](http://localhost:8000/admin/)

## Main Components
- **Game Model**: Stores game image, title, description, and up to 4 video links (with booleans for link presence)
- **Views**: Fetch NBA stats, render game lists, replay pages, and video pages
- **Templates**: Use Django templating for dynamic content and static files
- **Static/Media**: CSS for design, media for uploaded images

## Customization
- Add new games via the Django admin
- Update CSS in `static/` for custom styles
- Templates in `templates/` can be edited for layout changes

## Notes
- NBA stats are fetched from an external API in real time
- Images for games are stored in `media/pics/`
- The project is for educational/demo purposes and not for production use

## License
This project is provided for educational purposes. Please check NBA content usage rights before deploying publicly.

