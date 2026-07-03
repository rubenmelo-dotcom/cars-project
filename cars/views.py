from django.shortcuts import redirect, render
from .models import Car
from django.db.models import Q
from .forms import CarForm
from django.views import View
from django.views.generic import DetailView, ListView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.urls import reverse_lazy


class homeView(ListView):
    model = Car
    template_name = 'cars/index.html'
    context_object_name = 'cars'

    def get_queryset(self):
        queryset = super().get_queryset().order_by('-id')
        return queryset
    # queryset = Car.objects.all()
    
    # def get(self, request):
    #     cars = Car.objects.all()
        
    #     context = {
    #         'cars': cars,
    #     }

    #     return render(
    #         request,
    #         'cars/index.html',
    #         context,
    #     )


def _homeView(request):
    cars = Car.objects.all()
    
    context = {
        'cars': cars,
    }

    return render(
        request,
        'cars/index.html',
        context,
    )


class carView(DetailView):
    model = Car
    template_name = 'cars/car.html'
    context_object_name = 'car'



def _carView(request, pk):
    car = Car.objects.get(
        pk=pk
    )
    
    context = {
        'car': car,
    }

    return render(
        request,
        'cars/car.html',
        context,
    )


class carUpdateView(UpdateView):
    model = Car
    form_class = CarForm
    template_name = 'cars/update.html'

    def get_success_url(self):
        return reverse_lazy('cars:car', kwargs={'pk': self.object.pk})
    

class searchView(View):
    
    def get(self, request):
        search_value = request.GET.get('q', '')

        if search_value == '':
            return redirect('cars:home')
        
        cars = Car.objects.filter(
            Q(brand__name__icontains=search_value) |
            Q(model__icontains=search_value) |
            Q(factory_year__icontains=search_value) |
            Q(model_year__icontains=search_value)
        )
        
        context = {
            'cars': cars,
        }

        return render(
            request,
            'cars/search.html',
            context,
        )


def _searchView(request):
    search_value = request.GET.get('q', '')
    
    cars = Car.objects.filter(
        Q(brand__name__icontains=search_value) |
        Q(model__icontains=search_value) |
        Q(factory_year__icontains=search_value) |
        Q(model_year__icontains=search_value)
    )
    
    context = {
        'cars': cars,
    }

    return render(
        request,
        'cars/search.html',
        context,
    )


class createView(CreateView):
    model = Car
    form_class = CarForm
    template_name = 'cars/create.html'
    success_url = reverse_lazy('cars:home')

    # def get(self, request):
    #     form = CarForm()
        
    #     context = {
    #         'form': form,
    #     }

    #     return render(
    #         request,
    #         'cars/create.html',
    #         context,
    #     )

    # def post(self, request):
    #     form = CarForm(
    #         data=request.POST,
    #         files=request.FILES,
    #     )
        
    #     if form.is_valid():
    #         form.save()
    #         messages.success(request, 'Anúncio criado com sucesso.')
    #         return redirect('cars:home')

    #     messages.warning(request, 'Revise os dados informados.')

    #     context = {
    #         'form': form,
    #     }

    #     return render(
    #         request,
    #         'cars/create.html',
    #         context,
    #     )


def _createView(request):
    if request.method == 'POST':
        form = CarForm(
            data=request.POST,
            files=request.FILES,
        )
        
        if form.is_valid():
            form.save()
            return redirect('cars:home')

        context = {
            'form': form,
        }

        return render(
            request,
            'cars/create.html',
            context,
        )
    form = CarForm()
    
    context = {
        'form': form,
    }

    return render(
        request,
        'cars/create.html',
        context,
    )


class CarDeleteView(DeleteView):
    model = Car
    template_name = 'cars/delete.html'
    success_url = reverse_lazy('cars:home')
