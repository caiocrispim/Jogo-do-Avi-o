import pygame, random, cores, jogo, inimigos
pygame.init()

# Fontes
fonte = pygame.font.SysFont('Arial', 40)
fonte_grande = pygame.font.SysFont('Arial', 80)
fonte_pequena = pygame.font.SysFont('Arial', 20)


# Textos Bem-vindo
texto_bem_vindo = fonte_grande.render('Bem-vindo!', True, cores.CHUMBO)

texto_botao_inicio_1 = fonte.render('1 Player', True, cores.FUNDO_NOTURNO)
texto_botao_inicio_2 = fonte.render('2 Players', True, cores.FUNDO_NOTURNO)

# Textos derrota e vitória
texto_botao_v_d = fonte.render('Tentar de novo', True, cores.FUNDO_NOTURNO)

texto_derrota = fonte_grande.render('Você colidiu!', True, cores.TIJOLO)
texto_pontos_vitoria = fonte.render(f'Pontos: {jogo.pontos}', True, cores.PRATA_CLARO)


texto_vitoria = fonte_grande.render('Você ganhou!', True, cores.MOSTARDA)

texto_pontos_vitoria = fonte.render(f'Pontos: {jogo.pontos}', True, cores.PRATA_CLARO)

texto_informaçoes = fonte.render('Dados da partida', True, cores.PETROLEO)

texto_kills_foguete_sozinho = fonte_pequena.render(f'Você derrubou {jogo.kills_foguete} aviões inimigos com foguete', True, cores.NEON_AZUL)
texto_kills_foguete_junto = fonte_pequena.render(f'Vocês derrubaram {jogo.kills_foguete} aviões inimigos com foguete', True, cores.NEON_AZUL)

texto_kills_granada_sozinho = fonte_pequena.render(f'Você derrubou {jogo.kills_granada} aviões inimigos com granada', True, cores.NEON_AZUL)
texto_kills_granada_junto = fonte_pequena.render(f'Vocês derrubaram {jogo.kills_granada} aviões inimigos com granada', True, cores.NEON_AZUL)

texto_uso_escudo_sozinho = fonte_pequena.render(f'Você utilizou {jogo.uso_escudo} escudos', True, cores.NEON_AZUL)
texto_uso_escudo_junto = fonte_pequena.render(f'Vocês utilizaram {jogo.uso_escudo_1 + jogo.uso_escudo_2} escudos', True, cores.NEON_AZUL)


# Textos pause
texto_pause = fonte_grande.render('Pausado', True, cores.CHUMBO)

texto_botao_p = fonte.render('Voltar', True, cores.FUNDO_NOTURNO)


# Pontuação
texto_pontos = fonte.render(f'Pontos: {jogo.pontos}', True, cores.GRAFITE)


# Escudo texto
texto_escudo = fonte.render(f'Você tem {jogo.escudo_q} escudos', True, cores.CHUMBO)

texto_escudo_1 = fonte.render(f'O jogador 1 tem {jogo.escudo_q_1} escudos', True, cores.CHUMBO)
texto_escudo_2 = fonte.render(f'O jogador 2 tem {jogo.escudo_q_2} escudos', True, cores.CHUMBO)


# Boss
texto_vida_boss = fonte.render(f'Vida do boss: {inimigos.vida_boss}', True, cores.CHUMBO)