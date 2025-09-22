# Jogo em python
# UFMT

# =======================================
# BIBLIOTECAS
# =======================================

import pygame
import pygame.display
import random
from  pygame.locals import *

# =======================================
# FUNÇÕES E CLASSES
# =======================================

#CLASSE DO JOGADOR
class Player(pygame.sprite.Sprite):

    # FUNÇÃO QUE CRIA O JOGADOR 
    def __init__(self):
        super(Player, self).__init__()

        jogador_imagem = ('Jogador.png') # Imagem do jogador

        self.image = pygame.image.load(jogador_imagem).convert_alpha() # Carrega a imagem e transforma em png
        self.image = pygame.transform.scale(self.image, (190,60)) # Tamanho da imagem do jogador
        self.rect =  self.image.get_rect() # Cria o retangulo de colisão

    # FUNÇÃO DE MOVIMENTAÇÃO DO JOGADOR
    def update(self, pressed_keys):

        if (tecla_pressionada[K_UP]) or (tecla_pressionada[K_w]) :
            self.rect.move_ip(0,-5)
        if (tecla_pressionada[K_DOWN]) or (tecla_pressionada[K_s]):
            self.rect.move_ip(0,5) 
        if (tecla_pressionada[K_LEFT]) or (tecla_pressionada[K_a]):
            self.rect.move_ip(-5,0)
        if (tecla_pressionada[K_RIGHT]) or (tecla_pressionada[K_d]):
            self.rect.move_ip(5,0)

#CLASSE DO INIMIGO
class Enemy(pygame.sprite.Sprite):

    #FUNÇÃO QUE CRIA O INIMIGO
    def __init__(self):
        super(Enemy, self).__init__()

        inimigo_imagem = ('Inimigo.png') # Imagem do inimigo

        self.image = pygame.image.load(inimigo_imagem).convert_alpha() # Carrega a imagem e transforma em png
        self.image = pygame.transform.scale(self.image,(50,50)) # Tamanho da imagem do inimigo
        self.rect = self.image.get_rect(center=(tela_largura, random.randint(0,tela_altura))) # Cria o retangulo de colisão
        self.velocidade = random.uniform(1, 10)

    #FUNÇÃO QUE MOVIMENTA O INIMIGO
    def update(self):
         self.rect.move_ip(-self.velocidade,0)

         if self.rect.right < 0: # Quando chega na posição 0 no eixo X, ele deleta o inimigo
              self.kill()

# =======================================
# CONFIGURAÇÕES GERAIS E INICIALIZAÇÃO
# =======================================

# TELA
tela = pygame.display.set_mode((0,0), pygame.FULLSCREEN) # Inicializa a tela, em tela cheia (FULLSCREEN)

tela_largura = tela.get_width() # Pega a largura da janela
tela_altura = tela.get_height() # Pega a altura da janela

fundo = pygame.image.load('Fundo.jpg').convert() # Cria o fundo do jogo, com uma imagem tambem
fundo = pygame.transform.scale(fundo, (tela_largura, tela_altura)) # Deixa imagem do tamanho da tela, ou seja, ocupando toda a tela

# INIMIGOS E SPRITES
ADDENEMY = pygame.USEREVENT + 1 # Adiciona inimigos
pygame.time.set_timer(ADDENEMY, 500) # Adiciona inimigos a cada 500 milisegundos
        
pygame.init() # Iniciliza o jogo
player = Player() # player vai ser a classe Player()

# Cria os sprites e adiciona o player
inimigo = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

# =======================================
# LOOP
# =======================================

rodando = True # Variavel de controle

while rodando:
        
    tela.blit(fundo, (0, 0)) # Desenha na tela o fundo do jogo
        
    tecla_pressionada = pygame.key.get_pressed() # Pega o evento de pressionar tecla

    player.update(tecla_pressionada) # Atualiza a classe Player(), e leva consigo o parametro da tecla pressionada
    inimigo.update()  # Atualiza a classe Enemy()

    # Verifica se o jogador apertou ESC, fechou a janela ou morreu
    for event in pygame.event.get():
        if (event.type == KEYDOWN):
            if (event.key == K_ESCAPE):
                rodando = False
        elif (event.type == QUIT):
            rodando = False
        elif (event.type == ADDENEMY):
            novo_inimigo = Enemy()
            inimigo.add(novo_inimigo)
            all_sprites.add(novo_inimigo)

    # Verifica se o jogador colidiu com um inimigo
    if pygame.sprite.spritecollideany(player, inimigo): 
        player.kill() # Elimina o jogador

    # Desenha todas as entidades
    for entity in all_sprites: 
        tela.blit(entity.image, entity.rect)

    # Atualiza toda a tela [TEM QUE SER A ULTIMA COISA CHAMADA NO LOOP!]
    pygame.display.flip()       