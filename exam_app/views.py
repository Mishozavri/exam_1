from django.shortcuts import render
def home(request):
    return render(request, 'home.html')

def films(request):
    films = [
        'Joker': 'rating': 7.5,
        'dark night': 'rating': 9.1,
        'madam web': 'rating': 2.5,
    ]
    return render(request, 'films.html', {'films': films})