from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from catalog.models import Author, Genre, Book, BookInstance, Language

class Command(BaseCommand):
    help = "Seed LocalLibrary with demo data (idempotent)."

    def handle(self, *args, **options):
        # Languages
        en, _ = Language.objects.get_or_create(name="English")
        fr, _ = Language.objects.get_or_create(name="French")

        # Genres
        fantasy, _ = Genre.objects.get_or_create(name="Fantasy")
        scifi, _ = Genre.objects.get_or_create(name="Science Fiction")
        western, _ = Genre.objects.get_or_create(name="Western")
        poetry, _ = Genre.objects.get_or_create(name="Poetry")

        # Authors
        rothfuss, _ = Author.objects.get_or_create(first_name="Patrick", last_name="Rothfuss")
        anderson, _ = Author.objects.get_or_create(first_name="Poul", last_name="Anderson")
        doe, _ = Author.objects.get_or_create(first_name="Jane", last_name="Doe")

        # Books
        name_wind, _ = Book.objects.get_or_create(
            title="The Name of the Wind", author=rothfuss, language=en,
            defaults={
                'summary': "A legendary figure out of myth and story, Kvothe is a man who has become a myth in his own time.",
                'isbn': "9780756404079"
            }
        )
        wise_fear, _ = Book.objects.get_or_create(
            title="The Wise Man's Fear", author=rothfuss, language=en,
            defaults={
                'summary': "Kvothe searches for answers, attempting to uncover the truth about the mysterious Amyr, the Chandrian, and the death of his parents.",
                'isbn': "9780756407919"
            }
        )
        dueling_machine, _ = Book.objects.get_or_create(
            title="The Dueling Machine", author=anderson, language=en,
            defaults={
                'summary': "A classic science fiction novel about virtual reality dueling.",
                'isbn': "9780441167821"
            }
        )
        poem_book, _ = Book.objects.get_or_create(
            title="Selected Poems", author=doe, language=fr,
            defaults={
                'summary': "A collection of contemporary poetry exploring themes of love and loss.",
                'isbn': "9780486411095"
            }
        )

        # Attach genres (ManyToMany) – safe even if repeated
        name_wind.genre.add(fantasy)
        wise_fear.genre.add(fantasy)
        dueling_machine.genre.add(scifi)
        poem_book.genre.add(poetry)

        # BookInstances (status codes: 'm'=Maintenance, 'o'=On loan, 'a'=Available, 'r'=Reserved)
        def mk_instances(book):
            today = timezone.now().date()
            # Available
            BookInstance.objects.get_or_create(
                book=book, imprint="1st ed.", status='a',
                defaults={'id': None}  # Let Django generate UUID
            )
            # On loan
            BookInstance.objects.get_or_create(
                book=book, imprint="1st ed.", status='o',
                defaults={
                    'due_back': today + timedelta(days=14),
                    'id': None
                }
            )
            # Maintenance
            BookInstance.objects.get_or_create(
                book=book, imprint="Library copy", status='m',
                defaults={'id': None}
            )

        for b in (name_wind, wise_fear, dueling_machine, poem_book):
            mk_instances(b)

        self.stdout.write(self.style.SUCCESS("Seed complete."))
        self.stdout.write("Run server and visit /admin to inspect data.")

"""
RUN STEPS:

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser   # if you don't have one yet
python manage.py seed_locallibrary
python manage.py runserver
# Open http://127.0.0.1:8000/admin and log in.
"""
