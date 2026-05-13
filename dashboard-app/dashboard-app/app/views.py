from .extensions import appbuilder
from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from .models import Categoria, Producto
from flask_wtf.file import FileField, FileAllowed
from werkzeug.utils import secure_filename
from flask import request
import os
from wtforms import FileField
from markupsafe import Markup


class CategoriaModelView(ModelView):
    datamodel = SQLAInterface(Categoria)
    
    def imagen_miniatura(self, obj):
        if obj.imagen:
            return Markup(
                f'<img src="/static/uploads/{obj.imagen}" '
                f'width="60" height="60" '
                f'style="border-radius:5px;">'
            )
        return ""  
    
    add_form_extra_fields = {
        "imagen": FileField("Imagen")
    }

    edit_form_extra_fields = {
        "imagen": FileField("Imagen")
    }
    
    label_columns = { "nombre" : "Nombre",
                    "descripcion": "Descripcion",
                    "imagen": "Imagen",
                    "estado": "Estado",
                    "creado_en": "Creado en",
                    "actualizado_en":"Actualizado en"}
    list_columns= ["nombre", "descripcion", "estado", "creado_en"]
    
    add_columns = ["nombre", "descripcion", "imagen", "estado"]
    edit_columns = ["nombre", "descripcion", "imagen", "estado"]
    show_columns = ["nombre", "descripcion", "imagen", "estado", "creado_en","actualizado_en"]
    
    def pre_add(self, item):
        file = request.files.get("imagen")

        if file and file.filename:
            filename = secure_filename(file.filename)

            upload_path = os.path.join(
                os.path.dirname(__file__),
                "static/uploads",
                filename
            )

            file.save(upload_path)

            item.imagen = filename
    
    def pre_update(self, item):
        file = request.files.get("imagen")

        if file and file.filename:
            filename = secure_filename(file.filename)

            upload_path = os.path.join(
                os.path.dirname(__file__),
                "static/uploads",
                filename
            )

            file.save(upload_path)

            item.imagen = filename
    
    
class ProductoModelView(ModelView):
    datamodel = SQLAInterface(Producto)
    add_form_extra_fields = {
        "imagen": FileField("Imagen")
    }

    edit_form_extra_fields = {
        "imagen": FileField("Imagen")
    }
    
    label_columns = { "nombre" : "Nombre",
                    "descripcion": "Descripcion",
                    "precio" : "Precio",
                    "categorias": "Categoria",
                    "imagen": "Imagen",
                    "estado": "Estado",
                    "creado_en": "Creado en",
                    "actualizado_en":"Actualizado en"}
    list_columns= ["nombre", "precio", "categorias", "estado"]
    add_columns = ["nombre", "descripcion","precio","categorias", "imagen", "estado"]
    edit_columns = ["nombre", "descripcion","precio","categorias", "imagen", "estado"]
    show_columns = ["nombre", "descripcion", "precio", "imagen", "estado", "creado_en","actualizado_en"]
    
    def pre_add(self, item):
        file = request.files.get("imagen")

        if file and file.filename:
            filename = secure_filename(file.filename)

            upload_path = os.path.join(
                os.path.dirname(__file__),
                "static/uploads",
                filename
            )

            file.save(upload_path)

            item.imagen = filename
    def pre_update(self, item):
        file = request.files.get("imagen")

        if file and file.filename:
            filename = secure_filename(file.filename)

            upload_path = os.path.join(
                os.path.dirname(__file__),
                "static/uploads",
                filename
            )

            file.save(upload_path)

            item.imagen = filename
    
appbuilder.add_view(
        CategoriaModelView,
        "Categorias",
        icon="fa-info",
        category="Configuraciones",
        category_icon="fa-info"
    )
    
appbuilder.add_view(
        ProductoModelView,
        "Productos",
        icon="fa-info",
        category="Configuraciones",
        category_icon="fa-info"
    )