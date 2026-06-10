import pygame
import random
import math

pygame.init()

# ==========================
# TELA
# ==========================
LARGURA = 1400
ALTURA = 800

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Outro Mundo Assustador")

clock = pygame.time.Clock()

# ==========================
# CORES
# ==========================
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
AZUL = (120, 180, 255)
ROXO = (180, 0, 255)
AMARELO = (255, 220, 50)

# ==========================
# FONTES
# ==========================
fonte = pygame.font.SysFont("Georgia", 28, bold=True)
fonte_nome = pygame.font.SysFont("Georgia", 80, bold=True)

mensagem = "EU TE AMO ATÉ UM OUTRO MUNDO ASSUSTADOR"

# ==========================
# PARTÍCULAS
# ==========================
particulas = []
for _ in range(180):
    particulas.append({
        "x": random.randint(0, LARGURA),
        "y": random.randint(0, ALTURA),
        "vel": random.uniform(0.3, 1.4),
        "tam": random.randint(1, 3)
    })

# ==========================
# CHUVA BOTÕES
# ==========================
chuva = []
for _ in range(80):
    chuva.append({
        "x": random.randint(0, LARGURA),
        "y": random.randint(-ALTURA, 0),
        "vel": random.uniform(2, 6)
    })

tempo = 0

# ==========================
# CORAÇÃO
# ==========================
def coracao(x, y, s, c):
    pts = []
    for t in range(360):
        a = math.radians(t)
        px = 16 * math.sin(a) ** 3
        py = 13 * math.cos(a) - 5 * math.cos(2*a) - 2*math.cos(3*a) - math.cos(4*a)
        pts.append((x + px*s, y - py*s))
    pygame.draw.polygon(tela, c, pts)

# ==========================
# OLHO
# ==========================
def olho(cx, cy, mx, my):
    w, h = 170, 90

    pygame.draw.ellipse(tela, AMARELO, (cx-w//2, cy-h//2, w, h))

    dx, dy = mx-cx, my-cy
    dist = math.hypot(dx, dy)
    if dist:
        dx /= dist
        dy /= dist

    px = cx + dx*22
    py = cy + dy*22

    pygame.draw.ellipse(tela, PRETO, (px-8, py-30, 16, 60))
    pygame.draw.circle(tela, BRANCO, (int(px-10), int(py-12)), 4)

# ==========================
# LOOP
# ==========================
rodando = True

while rodando:
    clock.tick(60)
    tempo += 0.03

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            rodando = False

    mx, my = pygame.mouse.get_pos()

    # fundo
    tela.fill((10, 5, 20))

    # névoa simples
    for i in range(10):
        x = math.sin(tempo+i)*300 + LARGURA//2
        y = i*70
        fog = pygame.Surface((500,120), pygame.SRCALPHA)
        pygame.draw.ellipse(fog, (140,140,180,20), (0,0,500,120))
        tela.blit(fog, (x-250, y))

    # partículas
    for p in particulas:
        p["y"] -= p["vel"]
        if p["y"] < 0:
            p["y"] = ALTURA
            p["x"] = random.randint(0, LARGURA)

        c = (120,150,255)
        pygame.draw.circle(tela, c, (p["x"], int(p["y"])), p["tam"])

    # botão decorativo
    for i in range(8):
        bx = 160 + i*150
        by = 180 + math.sin(tempo*2+i)*25
        pygame.draw.circle(tela, AZUL, (int(bx), int(by)), 30)
        pygame.draw.circle(tela, PRETO, (int(bx), int(by)), 22)

    # nome oculto
    nome = fonte_nome.render("Eduarda", True, ROXO)
    nome.set_alpha(15)
    rect = nome.get_rect(center=(LARGURA//2, 430))
    hover = rect.collidepoint((mx,my))

    if hover:
        nome = fonte_nome.render("Eduarda", True, ROXO)
        sombra = fonte_nome.render("Eduarda", True, (60,0,90))
        tela.blit(sombra, (rect.x+4, rect.y+4))
        tela.blit(nome, rect)
    else:
        tela.blit(nome, rect)

    # olhos / corações
    if hover:
        coracao(LARGURA//2-150, 300, 3, ROXO)
        coracao(LARGURA//2+150, 300, 3, ROXO)
    else:
        olho(LARGURA//2-150, 300, mx, my)
        olho(LARGURA//2+150, 300, mx, my)

    # texto / chuva
    if hover:
        for b in chuva:
            b["y"] += b["vel"]
            if b["y"] > ALTURA:
                b["y"] = random.randint(-200,0)
                b["x"] = random.randint(0,LARGURA)

            pygame.draw.circle(tela, AZUL, (int(b["x"]), int(b["y"])), 12)
            pygame.draw.circle(tela, PRETO, (int(b["x"]), int(b["y"])), 6)

    else:
        x = (LARGURA - fonte.size(mensagem)[0])//2

        for i, l in enumerate(mensagem):
            txt = fonte.render(l, True, (180,180,255))
            sombra = fonte.render(l, True, (20,20,20))

            y = 650 + math.sin(tempo*4+i*0.25)*10

            tela.blit(sombra, (x+2, y+2))
            tela.blit(txt, (x, y))
            x += txt.get_width()

    pygame.display.flip()

pygame.quit()