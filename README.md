# Knowledge Studio Backend

A production-quality Django backend for Knowledge Studio - a knowledge operating system that allows exploring topics through multiple representations (Modes).

## Tech Stack

- **Backend Framework**: Django 6
- **API Framework**: Django REST Framework
- **Authentication**: Simple JWT (planned for future)
- **Database**: PostgreSQL (with SQLite support for local dev)
- **Containerization**: Docker & Docker Compose
- **Architecture**: Layered (View → Serializer → Controller → Service → Model)

## Project Structure

```
knowledge_studio/
├── config/               # Django project configuration
├── apps/
│   ├── common/           # Shared utilities, base classes, exceptions
│   │   ├── base_model.py
│   │   ├── base_controller.py
│   │   ├── base_service.py
│   │   ├── constants.py
│   │   ├── exceptions.py
│   │   ├── helpers.py
│   │   ├── mixins.py
│   │   ├── pagination.py
│   │   ├── utils.py
│   │   └── validators.py
│   ├── accounts/         # User management
│   │   ├── controllers.py
│   │   ├── services.py
│   │   └── ...
│   ├── notebooks/        # Notebook CRUD operations
│   │   ├── controllers.py
│   │   ├── services.py
│   │   └── ...
│   ├── topics/           # Topic management
│   │   ├── controllers.py
│   │   ├── services.py
│   │   └── ...
│   └── modes/            # Modes & Mode Responses
│       ├── controllers.py
│       ├── services.py
│       └── ...
├── manage.py
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

Each app follows this structure:
```
app/
├── migrations/
├── api/
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
├── models/
├── controllers.py        # Single file with all controller classes
├── services.py           # Single file with all service classes
├── admin.py
├── apps.py
├── tests.py
└── __init__.py
```

## Key Architecture Principles

1. **Thin Views**: Views only validate requests, call controllers, and return responses
2. **Fat Controllers**: Contain business logic and orchestrate services
3. **Lightweight Services**: Reusable operations that don't contain business workflows
4. **UUID Primary Keys**: All models use UUIDs for security and distributed systems
5. **JSON Metadata Support**: Flexible schema-less data storage
6. **RESTful APIs**: Clean and consistent API design

## Local Development Setup

### Prerequisites

- Python 3.13+
- pip
- Virtual environment (optional but recommended)

### Steps

1. **Clone and set up virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Apply migrations**:
   ```bash
   python manage.py migrate
   ```

4. **Run development server**:
   ```bash
   python manage.py runserver
   ```

## Docker Development Setup

### Using Docker Compose

1. **Build and start services**:
   ```bash
   docker-compose up --build
   ```

2. **Run migrations (if needed)**:
   ```bash
   docker-compose exec web python manage.py migrate
   ```

3. **Access the application**:
   The API will be available at `http://localhost:8000`

## API Endpoints

All endpoints are prefixed with `/api/`.

### Notebooks
- `GET /api/notebooks/` - List notebooks
- `POST /api/notebooks/` - Create notebook
- `GET /api/notebooks/<uuid:pk>/` - Retrieve notebook
- `PUT /api/notebooks/<uuid:pk>/` - Update notebook
- `PATCH /api/notebooks/<uuid:pk>/` - Partial update notebook
- `DELETE /api/notebooks/<uuid:pk>/` - Delete notebook

### Topics
- `GET /api/topics/` - List topics
- `POST /api/topics/` - Create topic
- `GET /api/topics/<uuid:pk>/` - Retrieve topic
- `PUT /api/topics/<uuid:pk>/` - Update topic
- `PATCH /api/topics/<uuid:pk>/` - Partial update topic
- `DELETE /api/topics/<uuid:pk>/` - Delete topic

### Modes
- `GET /api/modes/` - List modes
- `POST /api/modes/` - Create mode
- `GET /api/modes/<uuid:pk>/` - Retrieve mode
- `PUT /api/modes/<uuid:pk>/` - Update mode
- `PATCH /api/modes/<uuid:pk>/` - Partial update mode
- `DELETE /api/modes/<uuid:pk>/` - Delete mode

### Mode Responses
- `GET /api/modes/responses/` - List mode responses
- `POST /api/modes/responses/` - Create mode response
- `GET /api/modes/responses/<uuid:pk>/` - Retrieve mode response
- `PUT /api/modes/responses/<uuid:pk>/` - Update mode response
- `PATCH /api/modes/responses/<uuid:pk>/` - Partial update mode response
- `DELETE /api/modes/responses/<uuid:pk>/` - Delete mode response

## Running Tests

```bash
python manage.py test apps.notebooks.tests apps.topics.tests apps.modes.tests
```

## Future Enhancements

- **AI Integrations**: LLM API integration for mode response generation
- **Asynchronous Tasks**: Celery with Redis for background processing
- **Vector Database**: For semantic search and knowledge retrieval
- **Workspace Management**: Collaborative workspaces for users
- **Notes & Highlights**: Annotations on topics and mode responses
- **History & Versioning**: Full audit trail of all changes
- **Search & Filtering**: Advanced filtering and search capabilities
- **Notifications**: Real-time updates and notifications
- **Billing & Payments**: Subscription management (if applicable)
