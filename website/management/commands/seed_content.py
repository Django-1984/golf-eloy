from django.core.management.base import BaseCommand
from website.models import SiteSettings, Service, FAQ

class Command(BaseCommand):
    help = 'Carga el contenido inicial sin sobrescribir las ediciones existentes.'

    def handle(self, *args, **kwargs):
        SiteSettings.objects.get_or_create(pk=1, defaults={
            'headline': 'Tu golf. Más fácil. Más tuyo.',
            'intro': 'Clases de golf en Vera para empezar, mejorar y disfrutar. Con Eloy Arjona, a tu nivel y sin complicaciones.',
            'about_title': 'Entiende tu juego. Disfruta cada golpe.',
            'about': 'Soy Eloy Arjona y doy clases de golf en Valle del Este, Vera. Trabajo contigo desde tus primeros golpes hasta los detalles que marcan la diferencia en el campo.\n\nClases para adultos y niños, en español, inglés o francés. Una forma cercana de aprender, con explicaciones claras y práctica a tu ritmo.',
            'phone': '+34621244434', 'location': 'Av. Valle del Sol · 04620 Vera, Almería',
        })
        services = [
            ('Iniciación desde cero', 'Tu primer golpe', 'Agarre, postura y primeros golpes. Construye una buena base y empieza a disfrutar del golf.'),
            ('Técnica de swing', 'Encuentra tu ritmo', 'Entiende ese golpe que se repite y trabaja con claves claras para mejorar tu movimiento.'),
            ('Juego corto', 'Cerca del green', 'Approach, búnker y putt. Gana recursos y confianza en los golpes que más cuentan.'),
            ('Niños y familias', 'Mejor juntos', 'Clases dinámicas adaptadas a cada edad para descubrir el golf y aprender en familia.'),
            ('Clase en el campo', 'Lleva tu juego fuera', 'Elige el palo, plantea cada hoyo y aprende a tomar decisiones en situaciones reales.'),
        ]
        for order, (title, tag, description) in enumerate(services):
            Service.objects.get_or_create(title=title, defaults={'tag': tag, 'description': description, 'order': order})
        for order, (question, answer) in enumerate([
            ('¿Puedo empezar sin haber jugado nunca?', 'Sí. Las clases de iniciación parten de cero y se adaptan a tu ritmo.'),
            ('¿Hay clases para niños y familias?', 'Sí. Puedes consultar una propuesta adaptada a las edades y al nivel de vuestro grupo.'),
            ('¿En qué idiomas se imparten las clases?', 'Las clases pueden impartirse en español, inglés o francés.'),
            ('¿Cómo consulto precios y disponibilidad?', 'Escribe a Eloy por WhatsApp indicando qué clase te interesa y cuándo te vendría bien. Allí podrás confirmar precio, material y horario.'),
        ]):
            FAQ.objects.get_or_create(question=question, defaults={'answer': answer, 'order': order})
        self.stdout.write(self.style.SUCCESS('Contenido inicial preparado.'))
