import pygame
pygame.init()


# Tela
LARGURA, ALTURA = 1200, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption('Jogo do avião')


# Importações
import random, cores, inimigos, textos

# Relógio
relogio = pygame.time.Clock()


# Escurecer tela
overlay = pygame.Surface((LARGURA, ALTURA))
overlay.set_alpha(175)
overlay.fill((0,0,0))


# BackGround
bg = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\pixel-clouds-set-game-background\58cab525-a7f1-4940-866a-3c2db770e229.jpg').convert_alpha()
bg = pygame.transform.scale(bg, (LARGURA, ALTURA))

bg_inicio = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\airport-terminal.jpg').convert_alpha()
bg_inicio = pygame.transform.scale(bg_inicio, (LARGURA, ALTURA))

bg_derrota = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\crash-airplane-illustration\27251.jpg').convert_alpha()
bg_derrota = pygame.transform.scale(bg_derrota, (LARGURA, ALTURA))

bg_vitoria = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\realistic-football-champion-cup-illustration\8122461.jpg').convert_alpha()
bg_vitoria = pygame.transform.scale(bg_vitoria, (LARGURA, ALTURA))

pause_image = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\icons8-pausa-100.png').convert_alpha()
pause_image = pygame.transform.scale(pause_image, (100, 100))


# Player
player_image_1 = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\silhueta-de-caca-a-jato.png').convert_alpha()
player_image_1 = pygame.transform.scale(player_image_1, (100, 100))

pos_player_x_1 = 200
pos_player_y_1 = 100
tamanho_player_1 = 100

player_image_2 = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\kenney_tower-defense-top-down\PNG\Default size\towerDefense_tile271.png').convert_alpha()
player_image_2 = pygame.transform.scale(player_image_2, (100, 100))

pos_player_x_2 = 200
pos_player_y_2 = 300
tamanho_player_2 = 100


# Escudo
escudo_image = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\icons8-escudo-100.png').convert_alpha()
escudo_image = pygame.transform.scale(escudo_image, (60, 60))

pos_escudo_x = random.randint(120, 800)
pos_escudo_y = random.randint(120, ALTURA - 200)
tamanho_escudo = 60

ultimo_escudo = 0
intervalo_escudo = 20000
uso_escudo = 0
uso_escudo_1 = 0
uso_escudo_2 = 0
escudo_q = 0
escudo_q_1 = 0
escudo_q_2 = 0

# Bala
bala_image = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\bala.png').convert_alpha()
bala_image = pygame.transform.scale(bala_image, (30, 30))

pos_bala_x =+ pos_player_x_2
pos_bala_y =+ pos_player_y_2
tamanho_bala = 30

ultima_bala = 0
intervalo_bala = 1000
kills_bala = 0


# Foguete
foguete_image = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\kenney_tower-defense-top-down\PNG\Default size\Foguete_2.png').convert_alpha()
foguete_image = pygame.transform.scale(foguete_image, (40, 40))
foguete_image = pygame.transform.rotate(foguete_image, 270)

pos_foguete_x =+ pos_player_x_1
pos_foguete_y = pos_player_y_1
tamanho_foguete = 40

ultimo_foguete = 0
intervalo_foguete = 1500
kills_foguete = 0


# Granada
granada_image = pygame.image.load(r'C:\Users\Sistemas\Downloads\Coisas jogos\Granada.png').convert_alpha()
granada_image = pygame.transform.scale(granada_image, (60, 60))
granada_image = pygame.transform.rotate(granada_image, 45)

pos_granada_x = random.randint(120, 800)
pos_granada_y = random.randint(120, ALTURA - 200)
tamanho_granada = 60

ultima_granada = 0
intervalo_granada = 12500
kills_granada = 0


# Pontuação
pontos = 0


# Fontes
fonte = pygame.font.SysFont('Arial', 40)
fonte_grande = pygame.font.SysFont('Arial', 80)
fonte_pequena = pygame.font.SysFont('Arial', 20)

# Loop principal
rodando = True
estado = 'inicio'
escolha_do_player = ''

while rodando:

    # Tempo
    tempo_atual = pygame.time.get_ticks()


    # Mouse
    pos_mouse = pygame.mouse.get_pos()
    
    
    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False


        # Eventos
        elif evento.type == pygame.KEYDOWN:
            
            if evento.key == pygame.K_ESCAPE:
                
                if estado == 'jogando 1 player' or estado == 'jogando 2 players':
                    estado = 'pause'
                
                elif estado == 'pause':
                    estado = escolha_do_player
            
            elif evento.key == pygame.K_SPACE:
                
                if estado == 'derrota' or estado == 'vitoria':
                    inimigos.pos_inimigo_x1 = 1100
                    inimigos.pos_inimigo_x2 = 1100
                    pos_player_x_1 = 200
                    pos_player_x_2 = 200
                    kills_foguete = 0
                    kills_granada = 0
                    escudo_q = 0
                    escudo_q_1 = 0
                    escudo_q_2 = 0
                    pontos = 0
                    inimigos.vida_boss = 20
                    estado = escolha_do_player

       
        # Mudando o estado inicio -> partida
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if botao_inicio_1.collidepoint(pos_mouse):
                estado = 'jogando 1 player'
                escolha_do_player = estado
            elif botao_inicio_2.collidepoint(pos_mouse):
                estado = 'jogando 2 players'
                escolha_do_player = estado    

           
            # Mudando o estado derrota -> partida
            
            # Botão
            botao_x_d = 425
            botao_y_d = 350
            botao_tamanho_x_d = 275
            botao_tamanho_y_d = 125
                    
            botao_d = pygame.Rect(
            botao_x_d, botao_y_d,
            botao_tamanho_x_d, botao_tamanho_y_d
            )
            
            if botao_d.collidepoint(pos_mouse):
                inimigos.pos_inimigo_x1 = 1100
                inimigos.pos_inimigo_x2 = 1100
                pos_player_x_1 = 200
                pos_player_x_2 = 200
                kills_foguete = 0
                kills_granada = 0
                escudo_q_1 = 0
                escudo_q_2 = 0
                pontos = 0
                inimigos.vida_boss = 20
                estado = escolha_do_player
            
           
            # Mudando o estado vitória -> partida
            
            # Botão
            botao_x_v = 425
            botao_y_v = 350
            botao_tamanho_x_v = 275
            botao_tamanho_y_v = 125
                    
            botao_v = pygame.Rect(
            botao_x_v, botao_y_v,
            botao_tamanho_x_v, botao_tamanho_y_v
            )
            
            if botao_v.collidepoint(pos_mouse):
                inimigos.pos_inimigo_x1 = 1100
                inimigos.pos_inimigo_x2 = 1100
                pos_player_x_1 = 200
                pos_player_x_2 = 200
                kills_foguete = 0
                kills_granada = 0
                escudo_q_1 = 0
                escudo_q_2 = 0
                pontos = 0
                inimigos.vida_boss = 20
                estado = escolha_do_player


            # Mudando o estado pause -> partida
            
            # Botão
            botao_x_p = 450
            botao_y_p = 350
            botao_tamanho_x_p = 200
            botao_tamanho_y_p = 100
                            
            botao_p = pygame.Rect(
            botao_x_p, botao_y_p,
            botao_tamanho_x_p, botao_tamanho_y_p
            )
            
            if botao_p.collidepoint(pos_mouse):
                estado = escolha_do_player



    if estado == 'inicio':
        
        # Texto Bem-vindo
        tela.blit(bg_inicio, (0,0))
        tela.blit(textos.texto_bem_vindo, (400, 87))


        # Botão
        botao_x_inicio_1 = 325
        botao_y_inicio_1 = 350
        botao_tamanho_x_inicio_1 = 200
        botao_tamanho_y_inicio_1 = 100

        botao_x_inicio_2 = 625
        botao_y_inicio_2 = 350
        botao_tamanho_x_inicio_2 = 200
        botao_tamanho_y_inicio_2 = 100

        botao_inicio_1 = pygame.Rect(
            botao_x_inicio_1, botao_y_inicio_1,
            botao_tamanho_x_inicio_1, botao_tamanho_y_inicio_1
        )
       
        botao_inicio_2 = pygame.Rect(
            botao_x_inicio_2, botao_y_inicio_2,
            botao_tamanho_x_inicio_2, botao_tamanho_y_inicio_2
        )
       
        pygame.draw.rect(tela, cores.NEON_VERDE, botao_inicio_1)
        pygame.draw.rect(tela, cores.NEON_VERDE, botao_inicio_2)

        tela.blit(textos.texto_botao_inicio_1, (365, 375))
        tela.blit(textos.texto_botao_inicio_2, (660, 375))


    
    # Derrota
    if estado == 'derrota':
        tela.blit(bg_derrota, (0,0))
        tela.blit(overlay, (0,0))
                
        pygame.draw.rect(tela, cores.NEON_VERDE, botao_d)
                
        tela.blit(textos.texto_botao_v_d, (452, 385))

        # Texto derrota
        tela.blit(tela, (0,0))
        tela.blit(textos.texto_derrota, (400, 70))
        texto_pontos_derrota = textos.criar_texto_pontos(pontos)
        tela.blit(textos.texto_pontos_derrota, (500, 175))



    # Vitoria
    if estado == 'vitoria':
        tela.blit(bg_vitoria, (0,0))
        tela.blit(overlay, (0,0))
                
        pygame.draw.rect(tela, cores.NEON_VERDE, botao_v)

        tela.blit(textos.texto_botao_v_d, (452, 385))


        # Retângulo
        retangulo_x = 840
        retangulo_y  = 280
        tamanho_retangulo_x = 360
        tamanho_retangulo_y = 400

        retangulo = pygame.Rect(
            retangulo_x, retangulo_y,
            tamanho_retangulo_x, tamanho_retangulo_y
        )

        pygame.draw.rect(tela, cores.FUNDO_AZUL, retangulo)
        
        # Textos vitoria
        tela.blit(tela, (0,0))
       
        tela.blit(textos.texto_vitoria, (380, 70))
        texto_pontos_vitoria = textos.criar_texto_pontos(pontos)
        tela.blit(textos.texto_pontos_vitoria, (500, 175))
        tela.blit(textos.texto_informaçoes, (910, 280))
        
        if escolha_do_player == 'jogando 1 player':
            texto_kills_foguete_sozinho = textos.texto_kills_foguete_vitoria(kills_foguete)
            tela.blit(textos.texto_kills_foguete_sozinho, (850,350))
            texto_kills_granada_sozinho = textos.texto_kills_granada_vitoria(kills_granada)
            tela.blit(textos.texto_kills_granada_sozinho, (850,350))
            texto_uso_escudo_sozinho = textos.texto_uso_escudo_vitoria(uso_escudo)
            tela.blit(textos.texto_uso_escudo_sozinho, (850, 390))
        
        if escolha_do_player == 'jogando 2 players':
            texto_kills_foguete_junto = textos.texto_kills_foguete_vitoria(kills_foguete)
            tela.blit(textos.texto_kills_foguete_junto, (850,350))
            texto_kills_granada_junto = textos.texto_kills_granada_vitoria(kills_granada)
            tela.blit(textos.texto_kills_granada_junto, (850,350))
            texto_uso_escudo_junto = textos.texto_uso_escudo_vitoria(uso_escudo_1, uso_escudo_2)
            tela.blit(textos.texto_uso_escudo_junto, (850, 390))

    # Pause
    if estado == 'pause':
        tela.blit(bg, (0, 0))
            
        rel_x = LARGURA % bg.get_rect().width
        tela.blit(bg, (rel_x - bg.get_rect().width, 0))
        if rel_x < 1280:
            tela.blit(bg, (rel_x, 0)) 
        LARGURA -= 1

        # Texto pause
        tela.blit(textos.texto_pause, (425, 87))

        pygame.draw.rect(tela, cores.NEON_VERDE, botao_p)

        tela.blit(textos.texto_botao_p, (505, 375))

        

    # Partida
    if estado == 'jogando 1 player':
        
        # Movimentos do player
        teclas = pygame.key.get_pressed()
    
        if teclas[pygame.K_w] and pos_player_y_1 > 1:
            pos_player_y_1 -= 2
    
        if teclas[pygame.K_s] and pos_player_y_1 < 500:
            pos_player_y_1 += 2
    
        if teclas[pygame.K_d] and pos_player_x_1 < 700:
            pos_player_x_1 += 2
        
        if teclas[pygame.K_a] and pos_player_x_1 > 2:
            pos_player_x_1 -= 2

            
        # Tela em movimento
        tela.blit(bg, (0, 0))

        rel_x = LARGURA % bg.get_rect().width
        tela.blit(bg, (rel_x - bg.get_rect().width, 0))
        if rel_x < 1280:
            tela.blit(bg, (rel_x, 0))

        LARGURA -= 1


        # Botão de pause
        botao_x_p_j = 1100
        botao_y_p_j = 10
        botao_tamanho_x_p_j = 120
        botao_tamanho_y_p_j = 120
                                        
        botao_p_j = pygame.Rect(
        botao_x_p_j, botao_y_p_j,
        botao_tamanho_x_p_j, botao_tamanho_y_p_j
        )

        tela.blit(pause_image, (1090, 0))


        # Mudando o estado
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if botao_p_j.collidepoint(pos_mouse): 
                tempo_pause = pygame.time.get_ticks()
                estado = 'pause'


        # Desenhando
        tela.blit(inimigos.inimigo_image1, (inimigos.pos_inimigo_x1, inimigos.pos_inimigo_y1))
        tela.blit(inimigos.inimigo_image2, (inimigos.pos_inimigo_x2, inimigos.pos_inimigo_y2))
        tela.blit(player_image_1, (pos_player_x_1, pos_player_y_1))
        tela.blit(foguete_image, (pos_foguete_x, pos_foguete_y))
        tela.blit(granada_image, (pos_granada_x, pos_granada_y))
        tela.blit(escudo_image, (pos_escudo_x, pos_escudo_y))

        inimigos.pos_inimigo_x1 -= 1.5
        inimigos.pos_inimigo_x2 -= 1.5
        pos_foguete_x += 3


        # Resurgimento
        if inimigos.pos_inimigo_x1 < 0:
            inimigos.pos_inimigo_x1 = 1300
            inimigos.pos_inimigo_y1 = random.randint(0, ALTURA - 100)

        if inimigos.pos_inimigo_x2 < 0:
            inimigos.pos_inimigo_x2 = 1300
            inimigos.pos_inimigo_y2 = random.randint(0, ALTURA - 100)

        if tempo_atual - ultimo_foguete >= intervalo_foguete:
            ultimo_tiro = tempo_atual
            pos_foguete_x, pos_foguete_y = pos_player_x_1, pos_player_y_1

        if tempo_atual - ultima_granada >= intervalo_granada:
            ultima_granada = tempo_atual
            pos_granada_x = random.randint(50, 800)
            pos_granada_y = random.randint(50, ALTURA - 200)

        if tempo_atual - ultimo_escudo >= intervalo_escudo:
            ultimo_escudo = tempo_atual
            pos_escudo_x = random.randint(120, 800)
            pos_escudo_y = random.randint(120, ALTURA - 200)


        # Colisões
        player_1 = pygame.Rect(
            pos_player_x_1, pos_player_y_1,
            tamanho_player_1, tamanho_player_1
        )

        foguete = pygame.Rect(
            pos_foguete_x, pos_foguete_y,
            tamanho_foguete, tamanho_foguete
        )

        granada = pygame.Rect(
            pos_granada_x, pos_granada_y,
            tamanho_granada, tamanho_granada
        )

        escudo = pygame.Rect(
            pos_escudo_x, pos_escudo_y,
            tamanho_escudo, tamanho_escudo
        )


        # Verificando colisões
        if player_1.colliderect(inimigos.inimigo_colisao1):
            if escudo_q >= 1:
                escudo_q -= 1
                uso_escudo += 1
                pos_inimigo_x1 = 1300
                pos_inimigo_y1 = random.randint(0, ALTURA - 100)
            else:
                estado = 'derrota'
        
        
        if player_1.colliderect(inimigos.inimigo_colisao2):
            if escudo_q >= 1:
                escudo_q -= 1
                uso_escudo += 1
                pos_inimigo_x2 = 1300
                pos_inimigo_y2 = random.randint(0, ALTURA - 100)
            else:
                estado = 'derrota'

        if foguete.colliderect(inimigos.inimigo_colisao1):
            pontos += 1
            pos_inimigo_x1 = 1300
            pos_inimigo_y1 = random.randint(0, ALTURA - 100)
            pos_foguete_x = 2000
            kills_foguete += 1

        if foguete.colliderect(inimigos.inimigo_colisao2):
            pontos += 1
            pos_inimigo_x2 = 1300
            pos_inimigo_y2 = random.randint(0, ALTURA - 100)
            pos_foguete_x = 2000
            kills_foguete += 1

        if player_1.colliderect(granada):
            pos_inimigo_x1, pos_inimigo_x2 = 2000, 2000
            pos_granada_y = 2000
            pontos += 2
            kills_granada += 2
            if pontos >= 15:
                vida_boss -= 2
                pontos += 1

        if player_1.colliderect(escudo):
            pos_escudo_y = 2500
            escudo_q += 1
            
        if pontos >= 15:
            if foguete.colliderect(inimigos.boss):
                vida_boss -= 1
                pontos += 1
                pos_foguete_x = 2000


        # Pontos e escudo
        texto_pontos = textos.mostrar_pontos(pontos)
        tela.blit(texto_pontos, (10, 10))
        texto_escudo = textos.texto_uso_escudo(uso_escudo, uso_escudo_1, escolha_do_player)
        tela.blit(texto_escudo, (10, 50))


        # Dificultando
        if pontos >= 5:
            pos_inimigo_x1 -= 2
            pos_inimigo_x2 -= 2


        # Boss
        if pontos >= 15:
            tela.blit(inimigos.inimigo_image_boss, (inimigos.pos_boss_x, inimigos.pos_boss_y))
            if pos_boss_x > 850:
                pos_boss_x -= 2
            if vida_boss <= 0:
                estado = 'vitoria'

            texto_vida_boss = fonte.render(f'Vida do boss: {vida_boss}', True, cores.CHUMBO)
            tela.blit(textos.texto_vida_boss, (400, 10))

    
    
    if estado == 'jogando 2 players':

        # Movimentos do player 1
        teclas = pygame.key.get_pressed()
    
        if teclas[pygame.K_w] and pos_player_y_1 > 1:
            pos_player_y_1 -= 2
    
        if teclas[pygame.K_s] and pos_player_y_1 < 500:
            pos_player_y_1 += 2
    
        if teclas[pygame.K_d] and pos_player_x_1 < 700:
            pos_player_x_1 += 2
        
        if teclas[pygame.K_a] and pos_player_x_1 > 2:
            pos_player_x_1 -= 2


        # Movimentos do player 2
        if teclas[pygame.K_UP] and pos_player_y_2 > 1:
            pos_player_y_2 -= 2

        if teclas[pygame.K_DOWN] and pos_player_y_2 < 500:
            pos_player_y_2 += 2
            
        if teclas[pygame.K_RIGHT] and pos_player_x_2 < 700:
            pos_player_x_2 += 2
                
        if teclas[pygame.K_LEFT] and pos_player_x_2 > 2:
            pos_player_x_2 -= 2

            
        # Tela em movimento
        tela.blit(bg, (0, 0))

        rel_x = LARGURA % bg.get_rect().width
        tela.blit(bg, (rel_x - bg.get_rect().width, 0))
        if rel_x < 1280:
            tela.blit(bg, (rel_x, 0))

        LARGURA -= 1


        # Botão de pause
        botao_x_p_j = 1100
        botao_y_p_j = 10
        botao_tamanho_x_p_j = 120
        botao_tamanho_y_p_j = 120
                                       
        botao_p_j = pygame.Rect(
        botao_x_p_j, botao_y_p_j,
        botao_tamanho_x_p_j, botao_tamanho_y_p_j
        )

        tela.blit(pause_image, (1090, 0))


        # Mudando o estado
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if botao_p_j.collidepoint(pos_mouse): 
                tempo_pause = pygame.time.get_ticks()
                estado = 'pause'


        # Desenhando
        tela.blit(inimigos.inimigo_image1, (inimigos.pos_inimigo_x1, inimigos.pos_inimigo_y1))
        tela.blit(inimigos.inimigo_image2, (inimigos.pos_inimigo_x2, inimigos.pos_inimigo_y2))
        tela.blit(player_image_1, (pos_player_x_1, pos_player_y_1))
        tela.blit(player_image_2, (pos_player_x_2, pos_player_y_2))
        tela.blit(foguete_image, (pos_foguete_x, pos_foguete_y))
        tela.blit(granada_image, (pos_granada_x, pos_granada_y))
        tela.blit(escudo_image, (pos_escudo_x, pos_escudo_y))

        inimigos.pos_inimigo_x1 -= 1
        inimigos.pos_inimigo_x2 -= 1
        pos_foguete_x += 3


        # Resurgimento
        if inimigos.pos_inimigo_x1 < 0:
            inimigos.pos_inimigo_x1 = 1300
            inimigos.pos_inimigo_y1 = random.randint(0, ALTURA - 100)

        if inimigos.pos_inimigo_x2 < 0:
            inimigos.pos_inimigo_x2 = 1300
            inimigos.pos_inimigo_y2 = random.randint(0, ALTURA - 100)

        if tempo_atual - ultimo_foguete >= intervalo_foguete:
            ultimo_tiro = tempo_atual
            pos_foguete_x, pos_foguete_y = pos_player_x_1, pos_player_y_1

        if tempo_atual - ultima_granada >= intervalo_granada:
            ultima_granada = tempo_atual
            pos_granada_x = random.randint(50, 800)
            pos_granada_y = random.randint(50, ALTURA - 200)

        if tempo_atual - ultimo_escudo >= intervalo_escudo:
            ultimo_escudo = tempo_atual
            pos_escudo_x = random.randint(120, 800)
            pos_escudo_y = random.randint(120, ALTURA - 200)


        # Colisões
        player_1 = pygame.Rect(
            pos_player_x_1, pos_player_y_1,
            tamanho_player_1, tamanho_player_1
        )

        player_2 = pygame.Rect(
         pos_player_x_2, pos_player_y_2,
         tamanho_player_2, tamanho_player_2
        )

        foguete = pygame.Rect(
            pos_foguete_x, pos_foguete_y,
            tamanho_foguete, tamanho_foguete
        )

        granada = pygame.Rect(
            pos_granada_x, pos_granada_y,
            tamanho_granada, tamanho_granada
        )

        escudo = pygame.Rect(
            pos_escudo_x, pos_escudo_y,
            tamanho_escudo, tamanho_escudo
        )


        # Verificando colisões
        if player_1.colliderect(inimigos.inimigo_colisao1):
            if escudo_q_1 >= 1:
                escudo_q_1 -= 1
                uso_escudo_1 += 1
                inimigos.pos_inimigo_x1 = 1300
                inimigos.pos_inimigo_y1 = random.randint(0, ALTURA - 100)
            else:
                estado = 'derrota'

        if player_2.colliderect(inimigos.inimigo_colisao1):
            if escudo_q_2 >= 1:
                escudo_q_2 -= 1
                uso_escudo_2 += 1
                inimigos.pos_inimigo_x1 = 1300
                inimigos.pos_inimigo_y1 = random.randint(0, ALTURA - 100)
            else:
                estado = 'derrota'
        
        if player_1.colliderect(inimigos.inimigo_colisao2):
            if escudo_q_1 >= 1:
                escudo_q_1 -= 1
                uso_escudo_1 += 1
                inimigos.pos_inimigo_x2 = 1300
                inimigos.pos_inimigo_y2 = random.randint(0, ALTURA - 100)
            else:
                estado = 'derrota'

        if player_2.colliderect(inimigos.inimigo_colisao2):
            if escudo_q_2 >= 1:
                escudo_q_2 -= 1
                uso_escudo_2 += 1
                inimigos.pos_inimigo_x2 = 1300
                inimigos.pos_inimigo_y2 = random.randint(0, ALTURA - 100)
            else:
                estado = 'derrota'

        if foguete.colliderect(inimigos.inimigo_colisao1):
            pontos += 1
            inimigos.pos_inimigo_x1 = 1300
            inimigos.pos_inimigo_y1 = random.randint(0, ALTURA - 100)
            pos_foguete_x = 2000
            kills_foguete += 1

        if foguete.colliderect(inimigos.inimigo_colisao2):
            pontos += 1
            inimigos.pos_inimigo_x2 = 1300
            inimigos.pos_inimigo_y2 = random.randint(0, ALTURA - 100)
            pos_foguete_x = 2000
            kills_foguete += 1

        if player_1.colliderect(granada) or player_2.colliderect(granada):
            inimigos.pos_inimigo_x1, inimigos.pos_inimigo_x2 = 2000, 2000
            pos_granada_y = 2000
            pontos += 2
            kills_granada += 2
            if pontos >= 15:
                inimigos.vida_boss -= 2
                pontos += 1

        if player_1.colliderect(escudo):
            pos_escudo_y = 2500
            escudo_q_1 += 1

        if player_2.colliderect(escudo):
            pos_escudo_y = 2500
            escudo_q_2 += 1
            
        if pontos >= 15:
            if foguete.colliderect(inimigos.boss):
                inimigos.vida_boss -= 1
                pontos += 1
                pos_foguete_x = 2000


        # Pontos e escudo
        texto_pontos = textos.mostrar_pontos(pontos)
        tela.blit(texto_pontos, (10, 10))
        texto_escudo_1 = textos.texto_uso_escudo(uso_escudo, uso_escudo_1, escolha_do_player)
        tela.blit(texto_escudo_1, (10, 50))
        texto_escudo_2 = textos.texto_uso_escudo_2(uso_escudo_2, escolha_do_player)
        tela.blit(texto_escudo_2, (10, 100))
        
        
        # Dificultando
        if pontos >= 5:
            inimigos.pos_inimigo_x1 -= 2
            inimigos.pos_inimigo_x2 -= 2


        # Boss
        if pontos >= 15:
            tela.blit(inimigos.inimigo_image_boss, (pos_boss_x, inimigos.pos_boss_y))
            if pos_boss_x > 850:
                pos_boss_x -= 2
            if vida_boss <= 0:
                estado = 'vitoria'

            texto_vida_boss = fonte.render(f'Vida do boss: {vida_boss}', True, cores.CHUMBO)
            tela.blit(textos.texto_vida_boss, (400, 10))


            
                
        

# Classes com diferentes tipos de armas
# Tem que adicionar ataque além do foguete
# Visuais novos para cada classe ou adicionar para o player 2 enquanto não tem as classes pq o querido está igual ao player 1
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    pygame.display.flip()
    relogio.tick(360)
pygame.quit()