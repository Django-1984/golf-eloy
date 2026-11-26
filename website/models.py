from django.db import models


class SiteSettings(models.Model):
    name = models.CharField('nombre', max_length=100, default='Eloy Arjona')
    headline = models.CharField('titular', max_length=180, default='Tu mejor golf empieza aquí.')
    intro = models.TextField('introducción', default='Aprende a entender tu juego, gana confianza y disfruta de cada vuelta. Un entrenamiento pensado para ti, dentro y fuera del campo.')
    about_title = models.CharField('título de presentación', max_length=180, default='Menos dudas. Más confianza en tu juego.')
    about = models.TextField('presentación', default='Cada jugador tiene su propio punto de partida. La propuesta es sencilla: entender dónde estás, definir qué quieres mejorar y trabajar paso a paso hacia tu objetivo.')
    email = models.EmailField('email de contacto', blank=True)
    phone = models.CharField('teléfono', max_length=40, blank=True)
    location = models.CharField('ubicación', max_length=180, blank=True)
    hero_image = models.URLField('URL de fotografía principal (opcional)', blank=True)
    instagram = models.URLField(default='https://www.instagram.com/eloyarjona_golf/')
    whatsapp = models.CharField('WhatsApp con prefijo, solo números', max_length=20, default='34621244434')
    privacy = models.TextField('información de privacidad', blank=True, help_text='Completar con responsable, finalidad, base jurídica, conservación y derechos antes de publicar.')

    class Meta:
        verbose_name = 'configuración de la web'
        verbose_name_plural = 'configuración de la web'

    def __str__(self):
        return self.name

    @property
    def whatsapp_url(self):
        return 'https://wa.me/' + ''.join(c for c in self.whatsapp if c.isdigit())


class Service(models.Model):
    title = models.CharField('título', max_length=100)
    tag = models.CharField('etiqueta', max_length=60)
    description = models.TextField('descripción')
    detail = models.CharField('detalle', max_length=180, blank=True)
    order = models.PositiveIntegerField('orden', default=0)
    active = models.BooleanField('visible', default=True)

    class Meta:
        ordering = ['order', 'pk']
        verbose_name = 'servicio'

    def __str__(self):
        return self.title


class FAQ(models.Model):
    question = models.CharField('pregunta', max_length=240)
    answer = models.TextField('respuesta')
    order = models.PositiveIntegerField('orden', default=0)

    class Meta:
        ordering = ['order', 'pk']
        verbose_name = 'pregunta frecuente'

    def __str__(self):
        return self.question


class Inquiry(models.Model):
    name = models.CharField('nombre', max_length=100)
    email = models.EmailField('email')
    message = models.TextField('mensaje', max_length=3000)
    created_at = models.DateTimeField('fecha', auto_now_add=True)
    handled = models.BooleanField('atendida', default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'solicitud'
        verbose_name_plural = 'solicitudes'

    def __str__(self):
        return self.name
