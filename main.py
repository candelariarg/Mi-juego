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

#Cargar imagen del jugador
player_image = pygame.image.load('personaje.png')  # Asegúrate de tener esta imagen
player_image = pygame.transform.scale(player_image, (40, 40))  # Ajusta el tamaño según necesites
player_rect = player_image.get_rect()
player_rect.center = [WIDTH // 2, HEIGHT // 2]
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
    if keys[pygame.K_LEFT] and player_rect.left > 0:
        player_rect.x -= player_speed
    if keys[pygame.K_RIGHT] and player_rect.right < WIDTH:
        player_rect.x += player_speed
    if keys[pygame.K_UP] and player_rect.top > 0:
        player_rect.y -= player_speed
    if keys[pygame.K_DOWN] and player_rect.bottom < HEIGHT:
        player_rect.y += player_speed
    
    #Dibujar
    screen.fill(WHITE)  # Limpiar pantalla
    screen.blit(player_image, player_rect)  # Dibujar jugador
    
    #Actualizar pantalla
    pygame.display.flip()
    
    #Controlar FPS
    clock.tick(FPS)

#Salir del juego
pygame.quit()
sys.exit()