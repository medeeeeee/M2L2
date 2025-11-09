import discord
import random
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

fuentes= [ "https://reducereutilizarecicla.org/manualidades-ecologicas/", 
          "https://www.europapress.es/desconecta/lifestyle/noticia-20-manualidades-diy-dia-mundial-medio-ambiente-20150605100539.html",
          "https://arquitectura-sostenible.es/manualidades-sostenibles-casa/"
          ]
idea= ['Crear un canal ecológico en redes sociales: Un adolescente puede usar TikTok, Instagram o YouTube para compartir consejos, experimentos ecológicos caseros o datos curiosos sobre sostenibilidad. Al hacerlo, inspira a otros jóvenes a cuidar el planeta y multiplica el impacto de sus acciones.',
        'Mini compostaje en casa o escuela: Aunque no haya mucho espacio, se puede hacer compost en una botella o caja pequeña para aprovechar restos de frutas, verduras y cáscaras. Además, se puede usar ese abono para plantas del colegio o del barrio.',
        'Moda circular entre amigos: Organizar intercambios de ropa (“swap parties”) donde cada uno lleva prendas que ya no usa. Así se evita comprar nuevas, se reduce el desperdicio textil y se promueve la reutilización con estilo.',
        'Campañas digitales locales: Crear contenido o pequeños videos sobre problemas ambientales específicos del barrio, como basura en parques o derroche de agua, e incentivar a otros a actuar mediante retos ecológicos en redes.',
        'Construir eco-ladrillos: Rellenar botellas plásticas con residuos no reciclables para fabricar “eco-ladrillos” que pueden servir en proyectos de construcción sostenible o decoración.',
        'Reforestación con semillas nativas: Organizar con amigos una recolección de semillas de plantas autóctonas y sembrarlas en espacios degradados, macetas comunitarias o jardines escolares.',
        'Instalar estaciones de reciclaje en la escuela: Diseñar puntos de recolección de tapitas, pilas o botellas, y coordinar con centros de reciclaje para su correcta gestión.',
        'Proyectos de arte con basura: Crear murales o esculturas con materiales reciclados para generar conciencia ambiental a través del arte y la creatividad.',
        'Apagar el consumo digital fantasma: Promover entre amigos el hábito de desconectar cargadores, apagar consolas y reducir el tiempo de pantalla para disminuir el consumo energético invisible.',
        'Club verde juvenil: Formar un grupo ambiental dentro o fuera del colegio que organice limpiezas de espacios públicos, talleres de reciclaje y campañas educativas para inspirar a toda la comunidad escolar.']

contenedores= ("Briks (envases de leche o zumo): Muchos creen que van al contenedor de papel, pero en realidad deben ir al contenedor amarillo, ya que están hechos de una mezcla de cartón, plástico y aluminio., Tapas y tapones de botellas: A veces se tiran aparte, pero lo correcto es depositarlos junto con la botella de plástico en el contenedor amarillo. Es mejor cerrarlos para facilitar el reciclaje del conjunto., Papel de aluminio y bandejas metálicas: Aunque parecen distintos al plástico, también van al contenedor amarillo, ya que pertenecen a la categoría de envases metálicos reciclables., Papel sucio o servilletas usadas: Si el papel está manchado de grasa, comida o líquidos, no se recicla. Debe ir al contenedor marrón (orgánico) o, si no existe en tu zona, al contenedor gris (resto)., Cepillos de dientes y tubos de pasta: No se consideran envases reciclables comunes, así que deben ir al contenedor gris (resto). Sin embargo, algunas marcas tienen programas de reciclaje específicos., Cápsulas de café: No deben tirarse al contenedor amarillo. Las cápsulas de aluminio o plástico deben llevarse a puntos de recogida específicos en supermercados o tiendas de la marca.', Cristal de espejos o ventanas rotas: Aunque parezcan vidrio, no van al contenedor verde, porque tienen tratamientos químicos diferentes. Deben depositarse en puntos limpios o de residuos especiales., Tetrabriks de salsas o sopas: Igual que los briks de leche, van al contenedor amarillo, no al azul.', Bolsas biodegradables o compostables: Aunque parezcan de plástico, deben ir al contenedor marrón (orgánico) si se usan para residuos de comida, ya que están diseñadas para descomponerse., CDs, DVDs y cintas viejas: No son reciclables en los contenedores habituales. Se deben llevar a un punto limpio o de residuos tecnológicos, ya que contienen materiales plásticos y metálicos combinados.")

@bot.event
async def on_ready():
    print(f'iniciaste como {bot.user}')

@bot.command()
async def ideas(ctx):
    await ctx.send('aqui tienes una idea para poder ayudar al medio ambiente:' + random.choice(idea))


@bot.command()
async def fuentes_fiables(ctx):
    await ctx.send('aqui tienes una fuente con varias ideas:' + random.choice(fuentes))


@bot.command()
async def como_reciclo(ctx):
    await ctx.send('aqui tienes una lista con varios elementos que producen dudas al reciclar:' +  contenedores)

@bot.command()
async def hola(ctx):
    await ctx.send('Hola! Soy EcoBot, tu asistente para cuidar el medio ambiente. Usa los comandos $ideas, $fuentes_fiables y $como_reciclo para obtener información útil.')

@bot.command()
async def adiós(ctx):
    await ctx.send('adiós! Gracias por usar EcoBot. Recuerda siempre cuidar nuestro planeta. ¡Hasta la próxima!')


bot.run('no me robes el token')
