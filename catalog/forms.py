"""Формы приложения catalog."""

from django import forms

from .models import Product

# Слова, которые нельзя использовать в названии и описании товара.
FORBIDDEN_WORDS = (
    "казино",
    "биржа",
    "обман",
    "криптовалюта",
    "дешево",
    "полиция",
    "крипта",
    "бесплатно",
    "радар",
)


class ProductForm(forms.ModelForm):
    """Форма создания и редактирования товара.

    Проверяет обязательные поля, запрещённые слова и неотрицательную цену.
    Стили Bootstrap назначаются всем полям в ``__init__``.
    """

    class Meta:
        model = Product
        fields = ["name", "description", "image", "category", "price"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # В модели описание необязательное, но в форме оно нужно для карточки товара.
        self.fields["description"].required = True
        for field_name in ("name", "description", "category", "price"):
            self.fields[field_name].required = True

        for field in self.fields.values():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                css_class = "form-check-input"
            elif isinstance(widget, forms.Select):
                css_class = "form-select"
            else:
                css_class = "form-control"

            classes = widget.attrs.get("class", "").split()
            if css_class not in classes:
                classes.append(css_class)
            widget.attrs["class"] = " ".join(classes)

        self.fields["name"].widget.attrs.update(
            {"placeholder": "Например, Ноутбук Aurora 14"}
        )
        self.fields["description"].widget.attrs.update(
            {
                "rows": 4,
                "placeholder": (
                    "Расскажите о товаре: характеристики, комплектация, особенности."
                ),
            }
        )
        self.fields["image"].widget.attrs.update({"accept": "image/*"})
        self.fields["price"].widget.attrs.update(
            {"step": "0.01", "min": "0", "placeholder": "0.00"}
        )

    def _validate_forbidden_words(self, value, field_label):
        """Проверяет текст на запрещённые слова без учёта регистра."""
        lowered = value.lower()
        found = [word for word in FORBIDDEN_WORDS if word in lowered]
        if found:
            raise forms.ValidationError(
                f"{field_label} содержит запрещённые слова: {', '.join(found)}. "
                "Уберите их и попробуйте снова."
            )
        return value

    def clean_name(self):
        """Проверяет длину названия и отсутствие запрещённых слов."""
        name = self.cleaned_data["name"].strip()
        if len(name) < 3:
            raise forms.ValidationError(
                "Название должно содержать не менее 3 символов."
            )
        return self._validate_forbidden_words(name, "Название")

    def clean_description(self):
        """Проверяет описание на запрещённые слова."""
        description = self.cleaned_data["description"].strip()
        return self._validate_forbidden_words(description, "Описание")

    def clean_price(self):
        """Проверяет, что цена не отрицательная."""
        price = self.cleaned_data["price"]
        if price < 0:
            raise forms.ValidationError(
                "Цена не может быть отрицательной. "
                "Укажите 0 или положительное значение."
            )
        return price
