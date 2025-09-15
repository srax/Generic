# LocalLibrary (Django)

A Django-based library management system implementing the complete data layer for books, authors, genres, languages, and physical book copies with borrowing functionality.

## Features

- **Comprehensive Book Management**: Track books with authors, genres, languages, and physical copies
- **Author Management**: Store author information including birth/death dates
- **Lending System**: Track book instances with borrowing status and due dates
- **Case-Insensitive Uniqueness**: Genres and languages enforce case-insensitive unique names
- **Admin Interface**: Full Django admin integration with optimized list views and filters

## Models Overview

### Core Models

- **Genre**: Book genres with case-insensitive unique names
- **Language**: Natural languages (English, French, etc.) with case-insensitive unique names
- **Author**: Author information with names and optional birth/death dates
- **Book**: Book metadata including title, author, summary, ISBN, genres, and language
- **BookInstance**: Physical book copies with UUID IDs, loan status, and borrower tracking

### Relationships

- **Author ↔ Book**: One-to-many (one author can write multiple books)
- **Book ↔ Genre**: Many-to-many (books can have multiple genres)
- **Book ↔ Language**: One-to-one (each book has exactly one language)
- **Book ↔ BookInstance**: One-to-many (multiple physical copies per book)
- **BookInstance ↔ User**: Optional borrower relationship

## Quick Start

### Prerequisites

- Python 3.8+
- Django 5.2+

### Installation

1. **Clone and setup the project:**
   ```bash
   cd locallibrary
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install django
   ```

2. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

3. **Create a superuser:**
   ```bash
   python manage.py createsuperuser
   ```

4. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

5. **Access the admin interface:**
   - Open http://127.0.0.1:8000/admin/
   - Login with your superuser credentials

## Model Details

### Genre
- `name`: CharField(200, unique=True) - Genre name with case-insensitive uniqueness
- Includes helpful text for admin users

### Language
- `name`: CharField(200, unique=True) - Language name with case-insensitive uniqueness

### Author
- `first_name`: CharField(100) - Author's first name
- `last_name`: CharField(100) - Author's last name
- `date_of_birth`: DateField (optional) - Birth date
- `date_of_death`: DateField (optional) - Death date
- Ordered by last name, then first name

### Book
- `title`: CharField(200) - Book title
- `author`: ForeignKey(Author, RESTRICT) - Book author (prevents accidental deletion)
- `summary`: TextField(1000) - Brief book description
- `isbn`: CharField(13, unique=True) - 13-character ISBN
- `genre`: ManyToManyField(Genre) - Book genres
- `language`: ForeignKey(Language, RESTRICT) - Book language

### BookInstance
- `id`: UUIDField (Primary Key) - Unique UUID for each physical copy
- `book`: ForeignKey(Book, RESTRICT) - Associated book
- `imprint`: CharField(200) - Publisher/imprint information
- `due_back`: DateField (optional) - Due date for borrowed books
- `status`: CharField - Book availability status:
  - 'm': Maintenance
  - 'o': On loan
  - 'a': Available
  - 'r': Reserved
- `borrower`: ForeignKey(User, SET_NULL, optional) - Current borrower

## Admin Features

### Optimized List Views
- **Authors**: Display name, birth/death dates
- **Books**: Show title, author, genres, language, and ISBN with filtering
- **Book Instances**: Track status, due dates, borrowers, and UUIDs

### Search and Filtering
- **Books**: Search by title and ISBN, filter by language and author
- **Book Instances**: Filter by status and due date

### Custom Admin Layouts
- **Authors**: Grouped birth/death date fields
- **Book Instances**: Organized fieldsets for basic info and availability

## Database Constraints

### Case-Insensitive Uniqueness
Both Genre and Language models enforce case-insensitive unique names using database-level constraints:

```python
class Meta:
    constraints = [
        UniqueConstraint(
            Lower('name'),
            name='genre_name_case_insensitive_unique',
            violation_error_message="Genre already exists (case insensitive match)",
        ),
    ]
```

**Note**: This requires database support for expression indexes (fully supported on PostgreSQL). If using SQLite and encountering migration issues, the constraint can be removed and case-insensitive uniqueness enforced at the application level.

### Deletion Protection
- **RESTRICT** foreign keys prevent accidental cascade deletions:
  - Cannot delete an Author with associated Books
  - Cannot delete a Book with associated BookInstances
- **SET_NULL** for borrower relationship allows user deletion without affecting book instances

## Development

### Running Tests
```bash
python manage.py test catalog
```

### Database Reset
```bash
python manage.py flush
python manage.py migrate
```

### Adding Sample Data
Use the Django admin interface or create a data fixture:

```bash
python manage.py shell
```

Then create sample objects:
```python
from catalog.models import Genre, Language, Author, Book
genre = Genre.objects.create(name="Science Fiction")
language = Language.objects.create(name="English")
author = Author.objects.create(first_name="Isaac", last_name="Asimov")
book = Book.objects.create(
    title="Foundation",
    author=author,
    summary="A galactic empire in decline...",
    isbn="9780553293357",
    language=language
)
book.genre.add(genre)
```

## Technology Stack

- **Backend**: Django 5.2+
- **Database**: SQLite (development) / PostgreSQL (recommended for production)
- **Admin**: Django Admin with custom configurations
- **Authentication**: Django's built-in User model

## Project Structure

```
locallibrary/
├── catalog/                 # Main application
│   ├── models.py           # Database models
│   ├── admin.py            # Admin configuration
│   ├── migrations/         # Database migrations
│   └── ...
├── locallibrary/           # Project settings
│   ├── settings.py         # Django settings
│   └── ...
├── manage.py               # Django management script
└── README.md               # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and ensure they pass
5. Submit a pull request

## License

This project is for educational purposes and follows standard Django practices for library management systems.
