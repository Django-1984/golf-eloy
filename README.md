# Eloy Arjona · Golf coach

Web Django modular con diseño responsive azul noche, lima y blanco. Contenido y fotografías basados en el HTML y las capturas facilitadas por el propietario del proyecto. La fotografía `ia-tee` del material original no se utiliza. No se han trasladado cifras de reseñas ni testimonios pendientes de verificación.

## Arranque en Windows

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py seed_content
.\.venv\Scripts\python manage.py createsuperuser
.\.venv\Scripts\python manage.py runserver
```

Web: http://127.0.0.1:8000/ · Administración: http://127.0.0.1:8000/admin/

No hay usuarios ni contraseñas predeterminados. `seed_content` no sobrescribe las ediciones existentes.

## Organización

- `config/`: configuración por variables de entorno, rutas y entrada WSGI.
- `website/models.py`: configuración de contenido, servicios, preguntas y solicitudes.
- `website/admin.py`: edición de contenido y seguimiento de solicitudes.
- `website/forms.py` y `views.py`: validación y recepción de consultas.
- `templates/`: base reutilizable y secciones de la portada.
- `static/css/site.css`: sistema visual y adaptación móvil; colores en variables CSS.
- `static/img/`: fotografías locales del material proporcionado.

En el panel se pueden cambiar portada, presentación, teléfono, WhatsApp, Instagram, ubicación, imagen principal por URL y privacidad; añadir, ordenar u ocultar servicios; editar preguntas frecuentes y marcar solicitudes atendidas. El resto de fotografías y los títulos de sección se cambian en las plantillas. La web está en español; ES/EN/FR identifica los idiomas de las clases, no un selector de traducción.

## Consultas

Los botones de WhatsApp abren una conversación, sin enviar mensajes automáticamente. El formulario se muestra al completar el campo de privacidad en el panel. Guarda las solicitudes en la base de datos; no envía correos ni confirma reservas. Incluye CSRF, validación y campo trampa antispam. Para exposición pública añadir limitación de solicitudes en el proxy o infraestructura.

## Comprobaciones

```powershell
python manage.py check
python manage.py test
```

## Publicación

Repositorio Git local inicializado. No se ha creado repositorio remoto ni se ha publicado la web. Django necesita alojamiento Python; el alojamiento de Sites basado en Workers no ejecuta este backend.

Configurar variables del proceso: `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY` (secreto aleatorio) y `DJANGO_ALLOWED_HOSTS` (dominios separados por comas). El código no carga archivos `.env` automáticamente. Ejecutar migraciones y `collectstatic`, servir estáticos mediante el servidor web y usar un servidor WSGI de producción. SQLite sirve para desarrollo; para múltiples instancias configurar PostgreSQL y copias de seguridad. Revisar configuración de HTTPS según el proxy y ejecutar `python manage.py check --deploy` con los valores de producción.

Antes de publicar: verificar teléfono/dirección, permisos de uso de imágenes y completar los textos legales reales. Referencia: https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/
