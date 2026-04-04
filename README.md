# Voley Player List - Django Application

A Django application for managing a volleyball player list with CRUD (Create, Read, Update, Delete) operations.

## Features

- Add new volleyball players
- View player details (id, name, dateJoined, position, salary/payment, contactPerson)
- Update player information
- Delete players from the list

## Local Development

### Prerequisites
- Python 3.11+
- pip

### Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/EECE430Sp25-26GroupXX.git
cd mysite1
```

2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r mysite1/requirements.txt
```

4. Run migrations
```bash
python manage.py migrate
```

5. Start the development server
```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000/`

## Docker Deployment

### Build the Docker Image

```bash
docker build -t voleyplayerlist:latest .
```

### Run the Container

```bash
docker run -p 8000:8000 voleyplayerlist:latest
```

The application will be available at `http://localhost:8000/`

## Project Structure

- `myapp1/` - Django application containing models, views, templates
- `mysite1/` - Django project configuration and settings
- `manage.py` - Django management script
- `Dockerfile` - Docker configuration
- `requirements.txt` - Python dependencies

## Admin Panel

Access the Django admin panel at `http://localhost:8000/admin/`

## GitHub Integration

This project is hosted on GitHub at: [EECE430Sp25-26GroupXX](https://github.com/yourusername/EECE430Sp25-26GroupXX)

The Docker image is available at: [Docker Hub Repository](https://hub.docker.com/r/yourusername/voleyplayerlist)
