from django.shortcuts import render,HttpResponse 



def hola_mundo(request):
    return HttpResponse("""
                          <h1> hola mundo </h1>
                        """)

def pagina(request):
    return HttpResponse("""
                          <h1> Sitio web AURABOUTIQUE </h1>
                          <h3> vistete diferente,sientete unica <h3/>
                        """)






# Create your views here.