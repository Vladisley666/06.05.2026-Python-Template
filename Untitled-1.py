# forms.py
from django import forms
from .models import Restaurant

class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['name', 'specialization', 'address', 'website', 'phone']

# views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Restaurant
from .forms import RestaurantForm

# Завдання 5 та 8: Список усіх ресторанів + Пошук
def restaurant_list(request):
    query = request.GET.get('q')
    if query and query.strip():
        # Фільтрація за спеціалізацією (case-insensitive)
        restaurants = Restaurant.objects.filter(specialization__icontains=query.strip())
    else:
        restaurants = Restaurant.objects.all()
    return render(request, 'restaurants/list.html', {'restaurants': restaurants})

# Завдання 4: Додавання ресторану
def restaurant_add(request):
    if request.method == "POST":
        form = RestaurantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('restaurant_list')
    else:
        form = RestaurantForm()
    return render(request, 'restaurants/form.html', {'form': form, 'title': 'Додати ресторан'})

# Завдання 7: Редагування
def restaurant_edit(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    if request.method == "POST":
        form = RestaurantForm(request.POST, instance=restaurant)
        if form.is_valid():
            form.save()
            return redirect('restaurant_list')
    else:
        form = RestaurantForm(instance=restaurant)
    return render(request, 'restaurants/form.html', {'form': form, 'title': 'Редагувати'})

# Завдання 6: Видалення
def restaurant_delete(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    if request.method == "POST":
        restaurant.delete()
        return redirect('restaurant_list')
    return render(request, 'restaurants/confirm_delete.html', {'restaurant': restaurant})

# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.restaurant_list, name='restaurant_list'),
    path('add/', views.restaurant_add, name='restaurant_add'),
    path('edit/<int:pk>/', views.restaurant_edit, name='restaurant_edit'),
    path('delete/<int:pk>/', views.restaurant_delete, name='restaurant_delete'),
]

<!-- restaurants/list.html -->
<h1>Ресторани міста</h1>

<form method="GET" action="">
    <input type="text" name="q" placeholder="Пошук за спеціалізацією...">
    <button type="submit">Пошук</button>
</form>

<a href="{% url 'restaurant_add' %}">Додати новий ресторан</a>

<table border="1">
    <tr>
        <th>Назва</th>
        <th>Спеціалізація</th>
        <th>Адреса</th>
        <th>Дії</th>
    </tr>
    {% for res in restaurants %}
    <tr>
        <td>{{ res.name }}</td>
        <td>{{ res.specialization }}</td>
        <td>{{ res.address }}</td>
        <td>
            <a href="{% url 'restaurant_edit' res.pk %}">Редагувати</a>
            <a href="{% url 'restaurant_delete' res.pk %}">Видалити</a>
        </td>
    </tr>
    {% endfor %}
</table>

<!-- restaurants/form.html -->
<h1>{{ title }}</h1>
<form method="POST">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Зберегти</button>
</form>
<a href="{% url 'restaurant_list' %}">Назад до списку</a>

<!-- restaurants/confirm_delete.html -->
<h1>Видалити ресторан?</h1>
<p>Ви впевнені, що хочете видалити "{{ restaurant.name }}"?</p>
<form method="POST">
    {% csrf_token %}
    <button type="submit">Так, видалити</button>
    <a href="{% url 'restaurant_list' %}">Скасувати</a>
</form>

# models.py
from django.db import models

class Restaurant(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва")
    specialization = models.CharField(max_length=100, verbose_name="Спеціалізація")
    address = models.TextField(verbose_name="Адреса")
    website = models.URLField(blank=True, null=True, verbose_name="Вебсайт")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")

    def __str__(self):
        return self.name