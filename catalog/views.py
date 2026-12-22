"""Контроллеры приложения catalog на основе классов."""

from django.contrib import messages
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)

from .forms import ProductForm
from .models import Product


class HomeView(ListView):
    """Показывает главную страницу со всеми товарами каталога."""

    model = Product
    template_name = "catalog/home.html"
    context_object_name = "products"


class ContactsView(TemplateView):
    """Показывает страницу с контактной информацией."""

    template_name = "catalog/contacts.html"


class ProductDetailView(DetailView):
    """Показывает подробную информацию о товаре."""

    model = Product
    template_name = "catalog/product_detail.html"
    context_object_name = "product"


class ProductCreateView(CreateView):
    """Показывает форму и сохраняет новый товар в базу данных."""

    model = Product
    form_class = ProductForm
    template_name = "catalog/product_form.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"Товар «{self.object.name}» успешно добавлен в каталог.",
        )
        return response

    def get_success_url(self):
        return reverse("catalog:product_detail", kwargs={"pk": self.object.pk})


class ProductUpdateView(UpdateView):
    """Редактирует товар и перенаправляет на его страницу."""

    model = Product
    form_class = ProductForm
    template_name = "catalog/product_form.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"Товар «{self.object.name}» успешно обновлён.",
        )
        return response

    def get_success_url(self):
        return reverse("catalog:product_detail", kwargs={"pk": self.object.pk})


class ProductDeleteView(DeleteView):
    """Удаляет товар после подтверждения."""

    model = Product
    template_name = "catalog/product_confirm_delete.html"
    success_url = reverse_lazy("catalog:home")

    def form_valid(self, form):
        product_name = self.object.name
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"Товар «{product_name}» удалён из каталога.",
        )
        return response
