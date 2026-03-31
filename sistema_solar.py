import pygame
import math
import sys

class Planeta:
    # Corregido: angulo_inicial=0 (era un guion en tu código)
    def __init__(self, nombre, radio_orbita, radio, textura, 
                vel_orbital, vel_rotacion, angulo_inicial=0):
        self.nombre       = nombre
        self.radio_orbita = radio_orbita
        self.radio        = radio
        self.textura      = textura
        self.vel_orbital  = vel_orbital
        self.vel_rotacion = vel_rotacion
        self.angulo       = angulo_inicial    
        
        self.x = 0
        self.y = 0
        self.angulo_rotacion = 0

    def actualizar(self, cx, cy):
        # 1. Actualizar el ángulo de la órbita
        self.angulo += self.vel_orbital
        
        # 2. Calcular la posición X e Y usando trigonometría
        # Convertimos el ángulo a radianes para math.cos y math.sin
        rad = math.radians(self.angulo)
        self.x = cx + self.radio_orbita * math.cos(rad)
        self.y = cy + self.radio_orbita * math.sin(rad)
        
        # 3. Actualizar la rotación interna del planeta
        self.angulo_rotacion += self.vel_rotacion

    def dibujar(self, pantalla, fuente, mostrar_nombre=True):
        cx = pantalla.get_width() // 2
        cy = pantalla.get_height() // 2

        # Dibujar la órbita (el camino gris)
        pygame.draw.circle(pantalla, (60, 60, 60), (cx, cy), int(self.radio_orbita), 1)
        
        # Dibujar el cuerpo del planeta
        pos = (int(self.x), int(self.y))
        pygame.draw.circle(pantalla, self.textura, pos, self.radio)

        # Efecto de borde/brillo
        borde = tuple(min(255, c + 60) for c in self.textura)
        pygame.draw.circle(pantalla, borde, pos, self.radio, 2)

        # Línea de rotación (para ver cómo gira sobre su eje)
        rad_rot = math.radians(self.angulo_rotacion)
        lx = self.x + (self.radio - 2) * math.cos(rad_rot)
        ly = self.y + (self.radio - 2) * math.sin(rad_rot)
        pygame.draw.line(pantalla, (255, 255, 255), pos, (int(lx), int(ly)), 2)
        
        # Nombre del planeta
        if mostrar_nombre:
            texto = fuente.render(self.nombre, True, (220, 220, 220))
            pantalla.blit(texto, (int(self.x) + self.radio + 4, int(self.y) - 10))


class Satelite(Planeta):
    def __init__(self, nombre, radio_orbita, radio, textura, vel_orbital, vel_rotacion, objetivo, angulo_inicial=0):
        super().__init__(nombre, radio_orbita, radio, textura, vel_orbital, vel_rotacion, angulo_inicial)
        self.objetivo = objetivo

    def actualizar(self, cx, cy):
        if self.objetivo is not None:
            self.angulo += self.vel_orbital
            rad = math.radians(self.angulo)
            self.x = self.objetivo.x + self.radio_orbita * math.cos(rad)
            self.y = self.objetivo.y + self.radio_orbita * math.sin(rad)
            self.angulo_rotacion += self.vel_rotacion
        else:
            super().actualizar(cx, cy)

    def dibujar(self, pantalla, fuente, mostrar_nombre=True):
        if self.objetivo is not None:
            pygame.draw.circle(pantalla, (120, 120, 120), (int(self.objetivo.x), int(self.objetivo.y)), int(self.radio_orbita), 1)

        super().dibujar(pantalla, fuente, mostrar_nombre)

def main():
    pygame.init()
    ANCHO, ALTO = 900, 900
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Sistema Solar - Simulación")
    reloj = pygame.time.Clock()

    fuente = pygame.font.SysFont("Arial", 14)

    # Ajusté los radios de órbita para que todos los planetas entren en la ventana 900x900
    mercurio = Planeta("Mercurio", 70, 7, (169, 169, 169), 1.5, 5, 0)
    venus = Planeta("Venus", 120, 12, (230, 190, 150), 1.0, 3, 45)
    tierra = Planeta("Tierra", 170, 14, (100, 149, 237), 0.8, 2, 90)
    marte = Planeta("Marte", 220, 10, (188, 39, 50), 0.6, 1.5, 135)
    jupiter = Planeta("Júpiter", 270, 20, (210, 180, 140), 0.4, 1, 180)
    saturno = Planeta("Saturno", 320, 18, (218, 165, 32), 0.3, 0.8, 225)
    urano = Planeta("Urano", 370, 16, (175, 238, 238), 0.2, 0.6, 270)
    neptuno = Planeta("Neptuno", 420, 14, (72, 61, 139), 0.1, 0.4, 315)
    luna = Satelite("Luna", 40, 4, (220, 220, 220), 5, 15, tierra, 0)

    planetas = [mercurio, venus, tierra, luna, marte, jupiter, saturno, urano, neptuno]

    while True:
        cx, cy = ANCHO // 2, ALTO // 2
        
        # --- 1. Gestión de Eventos ---
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # --- 2. Lógica / Actualización ---
        for p in planetas:
            p.actualizar(cx, cy)

        # --- 3. Dibujo ---
        pantalla.fill((10, 10, 20)) # Espacio profundo (azul muy oscuro)
        
        # Dibujar el Sol en el centro
        pygame.draw.circle(pantalla, (255, 200, 0), (cx, cy), 30) # El Sol
        pygame.draw.circle(pantalla, (255, 255, 100), (cx, cy), 32, 2) # Brillo solar

        # Dibujar cada planeta
        for p in planetas:
            p.dibujar(pantalla, fuente)

        pygame.display.flip()
        reloj.tick(60) # 60 cuadros por segundo

if __name__ == "__main__":
    main()