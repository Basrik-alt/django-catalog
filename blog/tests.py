"""Тесты приложения blog."""

from django.test import TestCase
from django.urls import reverse

from .forms import BlogPostForm
from .models import BlogPost


class BlogPostModelTests(TestCase):
    """Проверяет модель блоговой записи."""

    def test_str_and_meta(self):
        post = BlogPost.objects.create(
            title="Как выбрать ноутбук",
            content="Текст статьи.",
        )

        self.assertEqual(str(post), "Как выбрать ноутбук")
        self.assertEqual(post._meta.verbose_name, "Блоговая запись")
        self.assertEqual(post._meta.verbose_name_plural, "Блоговые записи")
        self.assertFalse(post.is_published)
        self.assertEqual(post.views_count, 0)
        self.assertIsNotNone(post.created_at)

    def test_get_absolute_url(self):
        post = BlogPost.objects.create(title="Запись", content="Текст.")

        self.assertEqual(
            post.get_absolute_url(),
            reverse("blog:detail", args=[post.pk]),
        )


class BlogPostListViewTests(TestCase):
    """Проверяет список записей и фильтрацию опубликованных."""

    def setUp(self):
        self.published = BlogPost.objects.create(
            title="Опубликованная запись",
            content="Эта запись видна всем.",
            is_published=True,
        )
        self.draft = BlogPost.objects.create(
            title="Черновик записи",
            content="Эта запись ещё не опубликована.",
            is_published=False,
        )

    def test_list_shows_only_published_posts(self):
        response = self.client.get(reverse("blog:list"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/blogpost_list.html")
        self.assertTemplateUsed(response, "catalog/base.html")
        self.assertContains(response, self.published.title)
        self.assertNotContains(response, self.draft.title)
        self.assertQuerySetEqual(response.context["posts"], [self.published])

    def test_list_uses_common_menu(self):
        response = self.client.get(reverse("blog:list"))

        self.assertContains(response, reverse("blog:list"))
        self.assertContains(response, reverse("catalog:home"))
        self.assertContains(response, reverse("catalog:contacts"))


class BlogPostDetailViewTests(TestCase):
    """Проверяет страницу записи и счётчик просмотров."""

    def setUp(self):
        self.post = BlogPost.objects.create(
            title="Запись для просмотра",
            content="Содержимое записи.",
            is_published=True,
        )

    def test_detail_page_shows_post(self):
        response = self.client.get(reverse("blog:detail", args=[self.post.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/blogpost_detail.html")
        self.assertContains(response, self.post.title)
        self.assertContains(response, self.post.content)

    def test_detail_increments_views_count_on_each_open(self):
        self.client.get(reverse("blog:detail", args=[self.post.pk]))
        self.post.refresh_from_db()
        self.assertEqual(self.post.views_count, 1)

        self.client.get(reverse("blog:detail", args=[self.post.pk]))
        self.post.refresh_from_db()
        self.assertEqual(self.post.views_count, 2)

    def test_detail_returns_404_for_unknown_post(self):
        response = self.client.get(reverse("blog:detail", args=[self.post.pk + 100]))

        self.assertEqual(response.status_code, 404)


class BlogPostCrudTests(TestCase):
    """Проверяет создание, редактирование и удаление записей."""

    def setUp(self):
        self.post = BlogPost.objects.create(
            title="Старая запись",
            content="Старое содержимое.",
            is_published=False,
        )

    def test_create_page_shows_form(self):
        response = self.client.get(reverse("blog:create"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/blogpost_form.html")

    def test_create_post_saves_and_redirects_to_detail(self):
        response = self.client.post(
            reverse("blog:create"),
            {
                "title": "Новая запись",
                "content": "Содержимое новой записи.",
                "is_published": "on",
            },
        )

        post = BlogPost.objects.get(title="Новая запись")
        self.assertRedirects(
            response,
            reverse("blog:detail", args=[post.pk]),
        )
        self.assertTrue(post.is_published)

    def test_create_post_shows_errors_for_empty_form(self):
        response = self.client.post(reverse("blog:create"), {})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(BlogPost.objects.count(), 1)
        self.assertIn("title", response.context["form"].errors)
        self.assertIn("content", response.context["form"].errors)

    def test_update_post_saves_and_redirects_to_detail(self):
        response = self.client.post(
            reverse("blog:update", args=[self.post.pk]),
            {
                "title": "Обновлённая запись",
                "content": "Обновлённое содержимое.",
                "is_published": "on",
            },
        )

        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Обновлённая запись")
        self.assertEqual(self.post.content, "Обновлённое содержимое.")
        self.assertTrue(self.post.is_published)
        self.assertRedirects(
            response,
            reverse("blog:detail", args=[self.post.pk]),
        )

    def test_delete_post_removes_it_and_redirects_to_list(self):
        response = self.client.post(reverse("blog:delete", args=[self.post.pk]))

        self.assertRedirects(response, reverse("blog:list"))
        self.assertFalse(BlogPost.objects.filter(pk=self.post.pk).exists())


class BlogUrlTests(TestCase):
    """Проверяет адреса приложения блога."""

    def test_urls(self):
        self.assertEqual(reverse("blog:list"), "/blogs/")
        self.assertEqual(reverse("blog:create"), "/blogs/create/")
        self.assertEqual(reverse("blog:detail", args=[1]), "/blogs/1/")
        self.assertEqual(reverse("blog:update", args=[1]), "/blogs/1/update/")
        self.assertEqual(reverse("blog:delete", args=[1]), "/blogs/1/delete/")


class BlogPostFormTests(TestCase):
    """Проверяет стилизацию формы блога."""

    def test_checkbox_is_styled_as_form_element(self):
        form = BlogPostForm()

        self.assertIn(
            "form-check-input",
            form.fields["is_published"].widget.attrs["class"],
        )
