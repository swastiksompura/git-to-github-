from django .http import HttpResponse
def index(request):
    return  HttpResponse ('''<h1> hello world </h1>
                          <a href="/about">abot us </a><br>
                          <a href="/contact">contact us </a><br>
                          <a href="/product">product </a><br>
                          <a href="/services">services </a><br>
                          ''')
def about(request):
    return  HttpResponse ('''<h1> hello world im about</h1>
                          <a href="/">home us </a>
                          ''')  
def contact(request):
    return  HttpResponse ('''<h1> hello world im contact </h1>
                          <a href="/">home us </a>
                          ''')  
def product(request):
    return  HttpResponse ('''<h1> hello world im product</h1>
                          <a href="/">home us </a>
                          ''')    
def services(request):
    return  HttpResponse ('''<h1> hello world im services</h1>
                          <a href="/">home us </a>
                          ''')  