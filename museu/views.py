from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import DinossauroForm
from .models import Dinossauro


def home(request):
    entradas = request.session.get('entradas', 0) + 1
    request.session['entradas'] = entradas
    dinossauros = Dinossauro.objects.all()
    return render(request, 'museu/home.html', {
        'dinossauros': dinossauros,
        'entradas': entradas,
    })


def detalhe(request, dino_id):
    dino = get_object_or_404(Dinossauro, id=dino_id)
    outros_dinos = list(Dinossauro.objects.exclude(id=dino.id))
    return render(request, 'museu/detalhe.html', {
        'dino': dino,
        'outros_dinos': outros_dinos,
    })


@require_POST
def registrar_visita(request, dino_id):
    dino = get_object_or_404(Dinossauro, id=dino_id)
    dino.visitas += 1
    dino.save()
    return redirect('detalhe', dino_id=dino.id)


def cadastrar(request):
    if request.method == 'POST':
        form = DinossauroForm(request.POST)
        if form.is_valid():
            dino = form.save()
            return redirect('detalhe', dino_id=dino.id)
    else:
        form = DinossauroForm()
    return render(request, 'museu/cadastrar.html', {'form': form})