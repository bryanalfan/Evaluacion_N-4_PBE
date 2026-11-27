from django import forms

from .models import (
    Categoria,
    Destino,
    PaqueteTuristico,
    Reserva,
    Resena,
    Viajero,
)


class EstiloFormularioMixin:
    """Aplica clases comunes a los controles de cada ModelForm."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            clases = campo.widget.attrs.get("class", "")
            campo.widget.attrs["class"] = f"{clases} control".strip()


class CategoriaForm(EstiloFormularioMixin, forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion", "habilitado"]
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Ej.: Aventura"}),
            "descripcion": forms.TextInput(
                attrs={"placeholder": "Describe el tipo de experiencia"}
            ),
            "habilitado": forms.CheckboxInput(),
        }


class DestinoForm(EstiloFormularioMixin, forms.ModelForm):
    class Meta:
        model = Destino
        fields = [
            "nombre",
            "ciudad",
            "pais",
            "descripcion",
            "mejor_epoca",
            "habilitado",
        ]
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Nombre del destino"}),
            "ciudad": forms.TextInput(attrs={"placeholder": "Ciudad"}),
            "pais": forms.TextInput(attrs={"placeholder": "País"}),
            "descripcion": forms.Textarea(
                attrs={"placeholder": "Describe el destino", "rows": 4}
            ),
            "mejor_epoca": forms.TextInput(
                attrs={"placeholder": "Ej.: septiembre a marzo"}
            ),
            "habilitado": forms.CheckboxInput(),
        }


class ViajeroForm(EstiloFormularioMixin, forms.ModelForm):
    class Meta:
        model = Viajero
        fields = ["nombre", "correo", "telefono", "nacionalidad"]
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Nombre completo"}),
            "correo": forms.EmailInput(attrs={"placeholder": "nombre@ejemplo.cl"}),
            "telefono": forms.TextInput(attrs={"placeholder": "+56 9 1234 5678"}),
            "nacionalidad": forms.TextInput(attrs={"placeholder": "Nacionalidad"}),
        }


class PaqueteTuristicoForm(EstiloFormularioMixin, forms.ModelForm):
    class Meta:
        model = PaqueteTuristico
        fields = [
            "nombre",
            "descripcion",
            "destino",
            "categoria",
            "precio",
            "duracion_dias",
            "max_personas",
            "habilitado",
        ]
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Nombre del paquete"}),
            "descripcion": forms.Textarea(
                attrs={"placeholder": "Describe la experiencia", "rows": 4}
            ),
            "destino": forms.Select(),
            "categoria": forms.Select(),
            "precio": forms.NumberInput(attrs={"min": "0", "step": "0.01"}),
            "duracion_dias": forms.NumberInput(attrs={"min": "1"}),
            "max_personas": forms.NumberInput(attrs={"min": "1"}),
            "habilitado": forms.CheckboxInput(),
        }


class ReservaForm(EstiloFormularioMixin, forms.ModelForm):
    class Meta:
        model = Reserva
        fields = [
            "viajero",
            "paquete",
            "fecha_inicio",
            "cantidad_personas",
            "estado",
        ]
        widgets = {
            "viajero": forms.Select(),
            "paquete": forms.Select(),
            "fecha_inicio": forms.DateInput(attrs={"type": "date"}),
            "cantidad_personas": forms.NumberInput(attrs={"min": "1"}),
            "estado": forms.Select(),
        }

    def clean(self):
        datos = super().clean()
        paquete = datos.get("paquete")
        cantidad = datos.get("cantidad_personas")
        if paquete and cantidad and cantidad > paquete.max_personas:
            self.add_error(
                "cantidad_personas",
                f"Este paquete admite hasta {paquete.max_personas} personas por reserva.",
            )
        return datos


class ResenaForm(EstiloFormularioMixin, forms.ModelForm):
    class Meta:
        model = Resena
        fields = ["destino", "viajero", "puntuacion", "comentario"]
        widgets = {
            "destino": forms.Select(),
            "viajero": forms.Select(),
            "puntuacion": forms.NumberInput(attrs={"min": "1", "max": "5"}),
            "comentario": forms.Textarea(
                attrs={"placeholder": "Comparte tu experiencia", "rows": 4}
            ),
        }
