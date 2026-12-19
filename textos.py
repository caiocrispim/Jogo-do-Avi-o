import pygame, random, cores, inimigos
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


texto_vitoria = fonte_grande.render('Você ganhou!', True, cores.MOSTARDA)


texto_informaçoes = fonte.render('Dados da partida', True, cores.PETROLEO)

def texto_kills_foguete_vitoria(kills_foguete, escolha_do_player):
    if escolha_do_player == 'jogando 1 player':
        frase = f'Você derrubou {kills_foguete} aviões inimigos com foguete'
    elif escolha_do_player == 'jogando 2 players':
        frase = f'Vocês derrubaram {kills_foguete} aviões inimigos com foguete'
    return fonte_pequena.render(frase, True, cores.NEON_AZUL)

def texto_kills_granada_vitoria(kills_granada, escolha_do_player):
    if escolha_do_player == 'jogando 1 player':
        frase = f'Você derrubou {kills_granada} aviões inimigos com granada'
    elif escolha_do_player == 'jogando 2 players':
        frase = f'Vocês derrubaram {kills_granada} aviões inimigos com granada'
    return fonte_pequena.render(frase, True, cores.NEON_AZUL)

def texto_uso_escudo_vitoria(uso_escudo, uso_escudo_1, uso_escudo_2, escolha_do_player):
    if escolha_do_player == 'jogando 1 player':
        frase = f'Você utilizou {uso_escudo} escudos'
    elif escolha_do_player == 'jogando 2 players':
        frase = f'Vocês utilizaram {uso_escudo_1 + uso_escudo_2} escudos'
    return fonte_pequena.render(frase, True, cores.NEON_AZUL)

def texto_uso_escudo(uso_escudo, uso_escudo_1, escolha_do_player):
    if escolha_do_player == 'jogando 1 player':
        frase = f'Você tem {uso_escudo} escudos'
    elif escolha_do_player == 'jogando 2 players':
        frase = f'O player 1 tem {uso_escudo_1} escudos'
    return fonte_pequena.render(frase, True, cores.NEON_AZUL)

def texto_uso_escudo_2(uso_escudo_2, escolha_do_player):
    if escolha_do_player == 'jogando 1 player':
        pass
    elif escolha_do_player == 'jogando 2 players':
        frase = f'O player 2 tem {uso_escudo_2} escudos'
    return fonte_pequena.render(frase, True, cores.NEON_AZUL)


# Textos pause
texto_pause = fonte_grande.render('Pausado', True, cores.CHUMBO)

texto_botao_p = fonte.render('Voltar', True, cores.FUNDO_NOTURNO)


# Pontuação
def mostrar_pontos(pontos):
    return fonte.render(f'Pontos: {pontos}', True, cores.GRAFITE)