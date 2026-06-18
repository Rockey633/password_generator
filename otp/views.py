from django.shortcuts import render
import random, string

def index(request):
    return render(request, 'index.html')


def render1(request):

    password = ''

    if request.method == 'POST':

        chars = ''

        if request.POST.get('uppercase'):
            chars += string.ascii_uppercase
        if request.POST.get('lowercase'):
            chars += string.ascii_lowercase
        if request.POST.get('numbers'):
            chars += string.digits
        if request.POST.get('symbols'):
            chars += string.punctuation

        # length = int(request.POST.get('length', 12))
        length = request.POST.get('length')

        if length is None or length == "":
            return render(request, "index.html", {
                "popup_error": "Please select password length"
            })

        length = int(length)
                

        if chars:
            password = ''.join(random.choice(chars) for i in range(length))

    return render(request, 'render.html', {'password': password})