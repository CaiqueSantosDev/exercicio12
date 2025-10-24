from django.http import HttpResponse

def produto(request, nome):
    return HttpResponse(f"Produto selecionado: {nome.replace('-', ' ').title()}")
