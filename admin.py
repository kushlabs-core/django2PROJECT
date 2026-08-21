from django.contrib import admin
from .models import Article, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "title", "category", "status", "views_count", 
        "is_popular", "updated_at", "created_at"
    )
    list_display_links = ("title",)
    list_editable = ("status",)

    ordering = ("-created_at",)
    sortable_by = ("title", "views_count", "created_at")

    list_per_page = 10
    list_max_show_all = 50
    empty_value_display = r"¯\_(ツ)_/¯"

    list_filter = (
        "status",
        ("category", admin.RelatedOnlyFieldListFilter),
        "created_at",
    )

    search_fields = ("title", "content")

    fields = (
        ("title", "slug"),
        ("category", "status"),
        "content",
    )
    prepopulated_fields = {"slug": ("title",)}

    @admin.display(boolean=True, description="Популярна?")
    def is_popular(self, obj: Article) -> bool:
        return obj.views_count >= 100