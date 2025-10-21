import pygame
import sys

#Inicializar Pygame
pygame.init()

#Configuración de la ventana
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mi Primer Juego")

#Colores
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

#Jugador (círculo simple)
player_pos = [WIDTH // 2, HEIGHT // 2]
player_radius = 20
player_speed = 5

#Reloj para controlar FPS
clock = pygame.time.Clock()
FPS = 60

#Bucle principal del juego
running = True
while running:
    #Manejar eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    #Obtener teclas presionadas
    keys = pygame.key.get_pressed()
    
    #Movimiento del jugador
    if keys[pygame.K_LEFT] and player_pos[0] > player_radius:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT] and player_pos[0] < WIDTH - player_radius:
        player_pos[0] += player_speed
    if keys[pygame.K_UP] and player_pos[1] > player_radius:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN] and player_pos[1] < HEIGHT - player_radius:
        player_pos[1] += player_speed
    
    #Dibujar
    screen.fill(WHITE)  #Limpiar pantalla
    pygame.draw.circle(screen, BLUE, player_pos, player_radius)  #Dibujr jugador
    
    #Actualizar pantalla
    pygame.display.flip()
    
    #Controlar FPS
    clock.tick(FPS)

#Salir del juego
pygame.quit()
sys.exit()