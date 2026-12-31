"""Gera bio/index.html (sem preços) a partir do index.html.
Rode depois de mudar o index.html:  python3 gerar-bio.py"""
import pathlib, re

s = pathlib.Path("index.html").read_text(encoding="utf-8")

def troca(antes, depois, vezes=1):
    global s
    assert s.count(antes) >= 1, "não achei: " + antes
    s = s.replace(antes, depois, vezes)

# valores dos pacotes: sai o preço, fica o botão de orçamento
def sem_preco(m):
    href = re.search(r'href="(https://wa\.me/[^"]+)"', m.group(0)).group(1)
    return f'<div class="valor"><a class="btn" href="{href}">Pedir orçamento</a></div>'

s, n = re.subn(r'<div class="valor"><div class="preco">.*?</a></div>', sem_preco, s, flags=re.S)
assert n == 4, f"esperava 4 pacotes, achei {n}"

troca('<a href="#pacotes">Pacotes e preços</a>', '<a href="#pacotes">Pacotes</a>')
s, n = re.subn(r'<p class="intro">Preço fechado.*?</p>',
    '<p class="intro">Escolha o formato e me chame para um orçamento. Comece com uma arte avulsa para testar o padrão; se seu racha ou campeonato posta toda semana, veja os pacotes mensais.</p>', s, flags=re.S)
assert n == 1
troca('<meta property="og:url" content="https://gustavo-design.vercel.app/">',
      '<meta property="og:url" content="https://gustavo-design.vercel.app/bio">')
# caminhos absolutos: funcionam em /bio e em /bio/
s = re.sub(r'(?<=["\'])assets/', '/assets/', s)

# mensagens prontas do WhatsApp: tira o preço e pede orçamento
from urllib.parse import quote, unquote
def mensagem(m):
    t = unquote(m.group(2))
    if "R$" in t:
        t = re.sub(r"\s*\((?:a partir de )?R\$[^)]*\)", "", t)
        t = t.replace("Pode me passar os próximos passos?", "Pode me passar um orçamento?")
    return m.group(1) + quote(t, safe="")
s = re.sub(r'(wa\.me/\d+\?text=)([^"]+)', mensagem, s)
assert "R%24" not in s, "sobrou preço no WhatsApp"

assert not re.search(r'R\$\s*(<|\d)', s), "sobrou preço"
pathlib.Path("bio").mkdir(exist_ok=True)
pathlib.Path("bio/index.html").write_text(s, encoding="utf-8")
print("bio/index.html gerado")
