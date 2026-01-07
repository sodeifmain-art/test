from django.shortcuts import render, HttpResponse

# Create your views here.
def home(request):
    result = None

    if request.method == "POST":
        result = my_function()

    return render(request, "home.html", {"result": result})
def my_function():
    s = 0
    for i in range(1,200000):
        s += i**-2
    return str(s)
