import pygame
import math
import sys
import asyncio # Importamos asyncio para futuras mejoras de rendimiento con tareas asíncronas

# --- 1. DICCIONARIO DE DATOS (Agrégalo aquí) ---
DATOS_PLANETAS = {
    "Mercurio": {"gravedad": "3.7", "temp": "167°C", "desc": "El más cercano al Sol."},
    "Venus": {"gravedad": "8.87", "temp": "464°C", "desc": "Atmósfera densa y calor extremo."},
    "Tierra": {"gravedad": "9.81", "temp": "15°C", "desc": "Nuestro hogar con vida conocida."},
    "Luna": {"gravedad": "1.62", "temp": "-53°C", "desc": "Satélite natural de la Tierra."},
    "Marte": {"gravedad": "3.71", "temp": "-65°C", "desc": "El planeta rojo con rastros de agua."},
    "Júpiter": {"gravedad": "24.79", "temp": "-110°C", "desc": "Gigante gaseoso muy masivo."},
    "Saturno": {"gravedad": "10.44", "temp": "-140°C", "desc": "Famoso por sus anillos."},
    "Urano": {"gravedad": "8.69", "temp": "-195°C", "desc": "Gigante de hielo helado."},
    "Neptuno": {"gravedad": "11.15", "temp": "-201°C", "desc": "El más lejano y ventoso."}
}

class Planeta:
    def __init__(self, nombre, radio_orbita, radio, textura, 
                vel_orbital, vel_rotacion, angulo_inicial=0):
        self.nombre = nombre
        self.radio_orbita = radio_orbita
        self.radio = radio
        self.textura = textura
        self.vel_orbital = vel_orbital
        self.vel_rotacion = vel_rotacion
        self.angulo = angulo_inicial    
        self.x, self.y = 0, 0
        self.angulo_rotacion = 0
        self.datos = DATOS_PLANETAS.get(nombre, {"gravedad": "N/A", "temp": "N/A", "desc": ""})


    def actualizar(self, cx, cy):
        self.angulo += self.vel_orbital
        rad = math.radians(self.angulo)
        self.x = cx + self.radio_orbita * math.cos(rad)
        self.y = cy + self.radio_orbita * math.sin(rad)
        self.angulo_rotacion += self.vel_rotacion

    def clicado(self, pos_mouse):
        # Calculamos la distancia entre el mouse y el centro del planeta
        distancia = math.hypot(pos_mouse[0] - self.x, pos_mouse[1] - self.y)
        return distancia <= self.radio

    def dibujar(self, pantalla, fuente, es_seleccionado=False):
        pos = (int(self.x), int(self.y))
        
        # Órbita
        cx, cy = pantalla.get_width() // 2, pantalla.get_height() // 2
        pygame.draw.circle(pantalla, (60, 60, 60), (cx, cy), int(self.radio_orbita), 1)
        
        # Resaltar si está seleccionado
        if es_seleccionado:
            pygame.draw.circle(pantalla, (255, 255, 255), pos, self.radio + 5, 1)

        # Planeta
        pygame.draw.circle(pantalla, self.textura, pos, self.radio)
        borde = tuple(min(255, c + 60) for c in self.textura)
        pygame.draw.circle(pantalla, borde, pos, self.radio, 2)

class Satelite(Planeta):
    def __init__(self, nombre, radio_orbita, radio, textura, vel_orbital, vel_rotacion, objetivo, angulo_inicial=0):
        super().__init__(nombre, radio_orbita, radio, textura, vel_orbital, vel_rotacion, angulo_inicial)
        self.objetivo = objetivo

    def actualizar(self, cx, cy):
        if self.objetivo:
            self.angulo += self.vel_orbital
            rad = math.radians(self.angulo)
            self.x = self.objetivo.x + self.radio_orbita * math.cos(rad)
            self.y = self.objetivo.y + self.radio_orbita * math.sin(rad)
            self.angulo_rotacion += self.vel_rotacion

def mostrar_panel_info(pantalla, fuente, planeta):
    # Coordenadas y dimensiones del panel
    ancho_panel, alto_panel = 300, 180
    x, y = 20, 20
    
    # Dibujar fondo con transparencia (RGBA)
    superficie_ui = pygame.Surface((ancho_panel, alto_panel), pygame.SRCALPHA)
    pygame.draw.rect(superficie_ui, (20, 20, 40, 220), (0, 0, ancho_panel, alto_panel), border_radius=15)
    pygame.draw.rect(superficie_ui, (100, 100, 255, 255), (0, 0, ancho_panel, alto_panel), 2, border_radius=15)
    pantalla.blit(superficie_ui, (x, y))
    
    # Título (Nombre del Planeta)
    fuente_titulo = pygame.font.SysFont("Segoe UI", 22, bold=True)
    titulo = fuente_titulo.render(planeta.nombre.upper(), True, (255, 255, 100))
    pantalla.blit(titulo, (x + 20, y + 15))
    
    # Detalles técnicos
    lineas = [
        f"Gravedad: {planeta.datos['gravedad']} m/s²",
        f"Temperatura: {planeta.datos['temp']}",
        f"Distancia Relativa: {planeta.radio_orbita} UA*"
    ]
    
    for i, linea in enumerate(lineas):
        img = fuente.render(linea, True, (200, 200, 200))
        pantalla.blit(img, (x + 20, y + 55 + i * 25))
        
    # Descripción con ajuste de texto simple
    desc_fuente = pygame.font.SysFont("Segoe UI", 13, italic=True)
    desc_img = desc_fuente.render(planeta.datos['desc'], True, (150, 255, 150))
    pantalla.blit(desc_img, (x + 20, y + 140))
    
async def main(): # Convertimos main a una función asíncrona para futuras mejoras
    pygame.init()
    ANCHO, ALTO = 900, 900
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    reloj = pygame.time.Clock()
    fuente = pygame.font.SysFont("Segoe UI", 16) # Fuente más moderna

    # Planetas
    tierra = Planeta("Tierra", 170, 14, (100, 149, 237), 0.8, 2, 90)
    planetas = [
        Planeta("Mercurio", 70, 7, (169, 169, 169), 1.5, 5, 0),
        Planeta("Venus", 120, 12, (230, 190, 150), 1.0, 3, 45),
        tierra,
        Satelite("Luna", 40, 4, (220, 220, 220), 5, 15, tierra, 0),
        Planeta("Marte", 220, 10, (188, 39, 50), 0.6, 1.5, 135),
        Planeta("Júpiter", 270, 20, (210, 180, 140), 0.4, 1, 180),
        Planeta("Saturno", 320, 18, (218, 165, 32), 0.3, 0.8, 225),
        Planeta("Urano", 370, 16, (175, 238, 238), 0.2, 0.6, 270),
        Planeta("Neptuno", 420, 14, (72, 61, 139), 0.1, 0.4, 315)
    ]

    planeta_seleccionado = None

    while True:
        cx, cy = ANCHO // 2, ALTO // 2
        pos_mouse = pygame.mouse.get_pos()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            
            if evento.type == pygame.MOUSEBUTTONDOWN:
                encontrado = False
                for p in planetas:
                    if p.clicado(pos_mouse):
                        planeta_seleccionado = p
                        encontrado = True
                        break
                if not encontrado:
                    planeta_seleccionado = None

        # Actualización
        for p in planetas: p.actualizar(cx, cy)

        # Dibujo
        pantalla.fill((5, 5, 15))
        pygame.draw.circle(pantalla, (255, 200, 0), (cx, cy), 30) # Sol
        
        for p in planetas:
            p.dibujar(pantalla, fuente, p == planeta_seleccionado)

        if planeta_seleccionado:
            mostrar_panel_info(pantalla, fuente, planeta_seleccionado)

        pygame.display.flip()
        reloj.tick(60)
        await asyncio.sleep(0) # 3. agregamos un pequeño descanso para permitir otras tareas asíncronas en el futuro


if __name__ == "__main__":
    asyncio.run(main()) # Ejecutamos main como una función asíncrona para futuras mejoras de rendimiento con tareas asíncronas