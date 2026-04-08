from django.shortcuts import render
from .models import Book, Author, BookInstance, Genre, Language
from django.views import generic 

#Book detailed view 
class BookDetailView(generic.DetailView):
    model = Book

class BookListView(generic.ListView):
    model = Book
#Author detailed view 
class AuthorDetailView(generic.DetailView):
    model = Author

class AuthorListView(generic.ListView):
    model = Author

def index(request):
    """View function for home page of site."""

    # Generate counts of some of the main objects
    num_books = Book.objects.all().count()
    num_instances = BookInstance.objects.all().count()

    # Available books (status = 'a')
    num_instances_available = BookInstance.objects.filter(status__exact='a').count()

    # The 'all()' is implied by default.
    num_authors = Author.objects.count()

    #The all genres count
    num_genres = Genre.objects.count()

    context = {
        'num_books': num_books,
        'num_instances': num_instances,
        'num_instances_available': num_instances_available,
        'num_authors': num_authors,
        'num_genres': num_genres
    }

    # Render the HTML template index.html with the data in the context variable
    return render(request, 'index.html', context=context)
# Create your views here.
#def index(request):
 #   return render(request, 'index.html')

    #function for index, every function you need to put request. That's all we sent to the function 