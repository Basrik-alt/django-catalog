"""Формы приложения blog."""

from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    """Форма создания и редактирования записи блога.

    Все поля получают стили Bootstrap в ``__init__``, а чекбокс публикации
    выводится как элемент формы Bootstrap (``form-check-input``).
    """

    class Meta:
        model = BlogPost
        fields = ["title", "content", "preview", "is_published"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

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

        self.fields["title"].widget.attrs.update(
            {"placeholder": "Например, Как выбрать ноутбук для учёбы"}
        )
        self.fields["content"].widget.attrs.update(
            {"rows": 10, "placeholder": "Текст статьи."}
        )
        self.fields["preview"].widget.attrs.update({"accept": "image/*"})
