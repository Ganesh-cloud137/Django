from django.shortcuts import render
import time  # for unique keys

def home(request):
    item = request.GET.get('item')
    price = request.GET.get('price')

    if item and price:
        # Get existing dictionary from session or create a new one
        data_dict = request.session.get('data', {})

        # Create a unique key for each submission
        # Option 1: use timestamp
        key = f"{item}_{int(time.time() * 1000)}"

        data_dict[key] = {'item': item, 'price': price}

        # Save back to session
        request.session['data'] = data_dict

    return render(request, 'home.html')


def summary(request):
    data_dict = request.session.get('data', {})
    return render(request, 'summary.html', {'data_dict': data_dict})
