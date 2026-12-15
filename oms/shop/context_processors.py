from .models import Custumer, Category

def profile_data(request):

    context = {"header_categories": Category.objects.order_by("category_name")}

    if request.user.is_authenticated:

        profile, created = Custumer.objects.get_or_create(
            user=request.user
        )

        context["profile"] = profile

    return context