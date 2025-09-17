from django.shortcuts import render

def layout_page(request):
    return render(request, 'layout.html')