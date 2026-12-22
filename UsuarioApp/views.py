from .forms import UserCreateForm, ProfileCreateForm, UserUpdateForm, ProfileUpdateForm, AreaDocenteForm, UserFilterForm
from django.views.generic import ListView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse
from django.db.models import Q, Exists, OuterRef
from django.db import transaction
from django.db.models.deletion import ProtectedError
from django.core.exceptions import PermissionDenied
from allauth.account.models import EmailAddress
from django.contrib import messages
from core.mixins import AdministradorMixin
from .models import Profile, AreaDocente
from django.http import QueryDict
from django.utils.functional import cached_property


class UserListView(AdministradorMixin, ListView):
    model = User
    template_name = "pages/usuarios/usuarios_lista.html"
    context_object_name = "users"
    paginate_by = 9

    @cached_property
    def filter_form(self):
        return UserFilterForm(self.request.GET)

    def get_queryset(self):
        show_inactive = self.request.GET.get("inactive") == "1"

        queryset = User.objects.filter(is_active=not show_inactive).select_related(
            "profile__position_FK").annotate(email_verificado=Exists(
                EmailAddress.objects.filter(user=OuterRef("pk"), email__iexact=OuterRef("email"), verified=True)
            )).order_by("-id")

        if not self.filter_form.is_valid():
            return queryset.none()
        filters = self.filter_form.cleaned_data
        search_query = filters["search"]

        if search_query:
            queryset = queryset.filter(
                Q(username__icontains=search_query)
                | Q(first_name__icontains=search_query)
                | Q(last_name__icontains=search_query)
                | Q(email__icontains=search_query)
            )

        if filters["perfil"] == "ADMIN":
            queryset = queryset.filter(Q(is_superuser=True) | Q(profile__position_FK__permission_code__iexact="ADMIN"))
        elif filters["perfil"]:
            queryset = queryset.filter(is_superuser=False, profile__position_FK__permission_code__iexact=filters["perfil"])
        if filters["area"]:
            areas = [filters["area"]]
            if filters["area"] != AreaDocente.AMBOS:
                areas.append(AreaDocente.AMBOS)
            queryset = queryset.filter(is_superuser=False).filter(
                Q(profile__position_FK__permission_code__iexact="MANAGER", profile__area_docente__in=areas)
                | Q(profile__position_FK__permission_code__iexact="RESTRICTED", profile__carrera=filters["area"])
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        verification_users = [(user, user.email_verificado) for user in context["users"]]

        context["verification_users"] = verification_users
        context["placeholder"] = "Buscar por usuario, nombre o apellido"
        context["search_query"] = self.request.GET.get("search", "")
        context["show_inactive"] = self.request.GET.get("inactive") == "1"
        context["filter_form"] = self.filter_form
        query = QueryDict(mutable=True)
        if self.filter_form.is_valid():
            for key, value in self.filter_form.cleaned_data.items():
                if value:
                    query[key] = value
        if context["show_inactive"]:
            query["inactive"] = "1"
        context["pagination_query"] = query.urlencode()
        if context["show_inactive"]:
            query.pop("inactive", None)
        else:
            query["inactive"] = "1"
        context["toggle_query"] = query.urlencode()
        context["clear_query"] = "?inactive=1" if context["show_inactive"] else ""

        return context


class UserDeactivateView(AdministradorMixin, View):
    def post(self, request, pk, *args, **kwargs):
        user = get_object_or_404(User, pk=pk)

        if user.is_superuser:
            raise PermissionDenied("Esta cuenta está protegida.")

        if user == request.user:
            messages.error(request, "No puedes desactivar tu propio usuario.")
            return redirect("User")

        user.is_active = False
        user.save()

        messages.success(request, "Usuario desactivado correctamente.")
        return redirect("User")


class UserActivateView(AdministradorMixin, View):
    def post(self, request, pk, *args, **kwargs):
        user = get_object_or_404(User, pk=pk)
        if user.is_superuser:
            raise PermissionDenied("Esta cuenta está protegida.")
        user.is_active = True
        user.save()

        messages.success(request, "Usuario activado correctamente.")
        return redirect("User")


class UserDeleteView(AdministradorMixin, View):
    @transaction.atomic
    def post(self, request, pk):
        user = get_object_or_404(User.objects.select_for_update(), pk=pk)
        if user.is_superuser or user == request.user:
            raise PermissionDenied("Esta cuenta está protegida.")
        if user.is_active:
            messages.error(request, "Desactiva la cuenta antes de eliminarla.")
            return redirect("User")
        # Preserve educational ownership, memberships and histories, including
        # relationships that would otherwise cascade or clear their author.
        for relation in User._meta.related_objects:
            model = relation.related_model
            if model._meta.app_label in {
                "CliniTensDocenteApp", "CliniTensFichaApp", "CliniTensSimulacionApp", "FarmaTEFApp"
            } and model.objects.filter(**{relation.field.name: user}).exists():
                messages.error(request, "La cuenta tiene registros educativos asociados y debe permanecer desactivada.")
                return redirect(reverse("User") + "?inactive=1")
        try:
            user.delete()
        except ProtectedError:
            messages.error(request, "La cuenta tiene registros asociados y debe permanecer desactivada.")
        else:
            messages.success(request, "Cuenta eliminada correctamente.")
        return redirect(reverse("User") + "?inactive=1")


class UserCreateView(AdministradorMixin, View):
    template_name = "pages/usuarios/registro_usuario.html"

    def get(self, request, *args, **kwargs):
        user_form = UserCreateForm()
        profile_form = ProfileCreateForm(actor=request.user)

        context = {"user_form": user_form, "profile_form": profile_form}

        return render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        user_form = UserCreateForm(request.POST)
        profile_form = ProfileCreateForm(request.POST, request.FILES, actor=request.user)

        if user_form.is_valid() and profile_form.is_valid():
            with transaction.atomic():
                user = user_form.save()
                profile = profile_form.save(commit=False)
                profile.user_FK = user
                profile.save()
            messages.success(request, "Usuario creado con Éxito.")
            return redirect("Register")

        context = {"user_form": user_form, "profile_form": profile_form}

        return render(request, self.template_name, context)


class ProfileUpdateView(LoginRequiredMixin, View):
    template_name = "pages/perfil/perfil.html"

    def get(self, request, *args, **kwargs):
        user = request.user
        profile, _ = Profile.objects.get_or_create(user_FK=user)
        user_form = UserUpdateForm(instance=user)
        profile_form = ProfileUpdateForm(instance=profile)

        context = {"user_form": user_form, "profile_form": profile_form}

        return render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        user = request.user
        profile, _ = Profile.objects.get_or_create(user_FK=user)
        user_form = UserUpdateForm(request.POST, instance=user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            try:
                with transaction.atomic():
                    user_form.save()
                    profile_form.save()
                messages.success(request, "Perfil actualizado con éxito.")
            except (OSError, ValueError):
                messages.error(request, "Error al guardar la imagen")

            return redirect("Profile")

        context = {"user_form": user_form, "profile_form": profile_form}

        return render(request, self.template_name, context)


class UserTeacherAreaUpdateView(AdministradorMixin, View):
    template_name = "pages/usuarios/area_docente.html"

    def get_docente(self, request, pk):
        docente = get_object_or_404(
            User.objects.select_related("profile__position_FK"),
            pk=pk, profile__position_FK__permission_code="MANAGER",
        )
        if docente.is_superuser and docente.pk != request.user.pk:
            raise PermissionDenied("Esta cuenta está protegida.")
        return docente

    def get(self, request, pk):
        docente = self.get_docente(request, pk)
        form = AreaDocenteForm(instance=docente.profile)
        return render(request, self.template_name, {"docente": docente, "form": form})

    def post(self, request, pk):
        docente = self.get_docente(request, pk)
        form = AreaDocenteForm(request.POST, instance=docente.profile)
        if form.is_valid():
            updated = Profile.objects.filter(
                Q(user_FK__is_superuser=False) | Q(user_FK=request.user),
                pk=docente.profile.pk, position_FK__permission_code="MANAGER",
            ).update(area_docente=form.cleaned_data["area_docente"])
            if not updated:
                raise PermissionDenied("La cuenta ya no admite esta modificación.")
            messages.success(request, "Área docente actualizada.")
            return redirect("User")
        return render(request, self.template_name, {"docente": docente, "form": form})
