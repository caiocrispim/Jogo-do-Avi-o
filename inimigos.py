import pygame, random, cores
pygame.init()

# Imagens
inimigo_image1 = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\icons8-avião-100 (amarelo).png').convert_alpha()
inimigo_image1 = pygame.transform.scale(inimigo_image1, (100, 100))
inimigo_image1 = pygame.transform.rotate(inimigo_image1, 180)

inimigo_image2 = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\icons8-avião-100 (laranja).png').convert_alpha()
inimigo_image2 = pygame.transform.scale(inimigo_image2, (100, 100))
inimigo_image2 = pygame.transform.rotate(inimigo_image2, 180)

inimigo_image_boss = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\icons8-avião-100 (vermelho escuro).png').convert_alpha()
inimigo_image_boss = pygame.transform.scale(inimigo_image_boss, (250,250))
inimigo_image_boss = pygame.transform.rotate(inimigo_image_boss, 180)


# Variáveis
pos_inimigo_x1 = 2000
pos_inimigo_x2 = 2000
pos_inimigo_y1 = random.randint(100,  500)
pos_inimigo_y2 = random.randint(100,  500)
tamanho_inimigo = 100

pos_boss_x = 1100
pos_boss_y = 180
tamanho_boss = 250
vida_boss = 20


# Colisões
inimigo_colisao1 = pygame.Rect(
    pos_inimigo_x1, pos_inimigo_y1,
    tamanho_inimigo, tamanho_inimigo
)

inimigo_colisao2 = pygame.Rect(
    pos_inimigo_x2, pos_inimigo_y2,
    tamanho_inimigo, tamanho_inimigo
)

inimigo1 = inimigo_image1, inimigo_colisao1
inimigo2 = inimigo_image2, inimigo_colisao2

boss = pygame.Rect(
    pos_boss_x, pos_boss_y,
    tamanho_boss, tamanho_boss
)
