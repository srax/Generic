from django.contrib import admin
from .models import Author, Genre, Book, BookInstance, Language

# ---------- Admin Branding ----------
admin.site.site_header = "LocalLibrary Administration"
admin.site.site_title = "LocalLibrary Admin"
admin.site.index_title = "Site administration"

# ---------- Inlines ----------
class BookInstanceInline(admin.TabularInline):
    model = BookInstance
    extra = 0
    fields = ('imprint', 'status', 'due_back', 'id')
    readonly_fields = ('id',)

# ---------- ModelAdmin classes ----------
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'date_of_birth', 'date_of_death')
    search_fields = ('first_name', 'last_name')
    ordering = ('last_name', 'first_name')
    fields = ['first_name', 'last_name', ('date_of_birth', 'date_of_death')]

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'display_genre')
    list_filter = ('author', 'genre')
    search_fields = ('title', 'author__first_name', 'author__last_name')
    inlines = [BookInstanceInline]

@admin.register(BookInstance)
class BookInstanceAdmin(admin.ModelAdmin):
    list_display = ('book', 'status', 'due_back', 'id')
    list_filter = ('status', 'due_back')
    date_hierarchy = 'due_back'
    raw_id_fields = ('book',)
    fieldsets = (
        (None, {'fields': ('book', 'imprint', 'id')}),
        ('Availability', {'fields': ('status', 'due_back')}),
    )
    actions = ['mark_as_available']

    def mark_as_available(self, request, queryset):
        # assumes 'a' is the code for Available as per MDN tutorial
        updated = queryset.update(status='a', due_back=None)
        self.message_user(request, f"{updated} instance(s) marked as Available.")
    mark_as_available.short_description = "Mark selected book instances as available"

# Simple registrations
@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    search_fields = ('name',)

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    search_fields = ('name',)

# ---------- QA checklist (manual) ----------
# 1) Index shows Catalog models; 2) Author list has 4 columns; 3) Book list shows display_genre;
# 4) Book page contains BookInstanceInline with extra=0; 5) BookInstance list has filters + date_hierarchy;
# 6) Custom action 'Mark selected book instances as available' works; 7) No errors when seeding multiple times.