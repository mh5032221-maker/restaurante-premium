"""
Novo Farol da Barra — Restaurante & Delivery
Aplicação Flask principal
"""

from flask import Flask, render_template

app = Flask(__name__)


# ---------- Cardápio Semanal (Prato do Dia) ----------
CARDAPIO_SEMANAL = [
    {
        "dia": "Segunda-feira",
        "icone": "fa-calendar-day",
        "pratos": [
            "Virado à Paulista",
            "Picadinho / Costela",
            "Frango ao Molho",
            "Churrasco Misto",
            "Macarrão c/ Frango ao Molho",
        ]
    },
    {
        "dia": "Terça-feira",
        "icone": "fa-calendar-day",
        "pratos": [
            "Frango ao Molho",
            "Picadinho / Costela",
            "Dobradinha / Bife a Rolê",
            "Churrasco Misto",
            "Macarrão c/ Frango ao Molho",
        ]
    },
    {
        "dia": "Quarta-feira",
        "icone": "fa-calendar-day",
        "pratos": [
            "Feijoada / Frango ao Molho",
            "Picadinho / Costela",
            "Macarrão c/ Frango ao Molho",
            "Strogonoff / Churrasco Misto",
        ]
    },
    {
        "dia": "Quinta-feira",
        "icone": "fa-calendar-day",
        "pratos": [
            "Picadinho / Costela",
            "Macarrão c/ Frango ao Molho",
            "Churrasco Misto",
            "Macarrão c/ Galinha Caipira",
            "Carne de Panela",
        ]
    },
    {
        "dia": "Sexta-feira",
        "icone": "fa-calendar-day",
        "pratos": [
            "Rabada / Peixe",
            "Costela / Picadinho",
            "Frango ao Molho",
            "Churrasco Misto",
            "Macarrão c/ Frango ao Molho",
        ]
    },
    {
        "dia": "Sábado",
        "icone": "fa-calendar-day",
        "pratos": [
            "Feijoada",
            "Picadinho / Costela",
            "Churrasco Misto",
            "Macarrão c/ Frango ao Molho",
            "Strogonoff",
        ]
    },
]


# ---------- Avaliações de Clientes ----------
AVALIACOES = [
    {
        "nome": "Mariana L.",
        "nota": 5,
        "texto": "Lugar extremamente aconchegante, comida ótima e atendimento excelente!! Almocei o Prato Feito de Peixe e Camarão, muito bem servido e sabor incrível. Fui atendida muito bem e surpreendida pelo preço realmente acessível!",
        "data": "Maio 2026",
        "tipo": "Refeição no local · Almoço",
        "notas": {"comida": 5, "servico": 5, "ambiente": 5}
    },
    {
        "nome": "Carlos R.",
        "nota": 4,
        "texto": "Lugar simples, como todo restaurante de bairro é!!! Tem bom atendimento, ambiente normal pelo bairro... A comida é muito bem servida e com ótimo sabor!!! Só precisa ser um pouco mais quente!!!! Preço bom... A feijoada grande dá pra 4 pessoas comerem muito bem!!!!",
        "data": "Abril 2026",
        "tipo": "Refeição no local · Almoço",
        "notas": {"comida": 5, "servico": 4, "ambiente": 4}
    },
    {
        "nome": "Fernanda S.",
        "nota": 5,
        "texto": "Melhor Prato Feito da região! Sempre volto para o churrasco misto, que é muito bem temperado. O atendimento é rápido e o pessoal é super simpático. Recomendo demais, preço justo e comida caseira de verdade!",
        "data": "Março 2026",
        "tipo": "Refeição no local · Almoço",
        "notas": {"comida": 5, "servico": 5, "ambiente": 5}
    },
    {
        "nome": "Roberto M.",
        "nota": 5,
        "texto": "Peço sempre pelo iFood e a comida chega quentinha e bem embalada. A costela desfiada é sensacional! Porção generosa e sabor caseiro que faz a gente se sentir em casa. Virou meu restaurante favorito do bairro.",
        "data": "Maio 2026",
        "tipo": "Delivery · Almoço",
        "notas": {"comida": 5, "servico": 5, "ambiente": 5}
    },
    {
        "nome": "Juliana P.",
        "nota": 5,
        "texto": "Vim conhecer por indicação e não me arrependi! O virado à paulista de segunda é imperdível. Ambiente tranquilo, Wi-Fi funcionando bem e preço super acessível. Já trouxe toda a família!",
        "data": "Abril 2026",
        "tipo": "Refeição no local · Almoço",
        "notas": {"comida": 5, "servico": 5, "ambiente": 5}
    },
    {
        "nome": "Anderson T.",
        "nota": 4,
        "texto": "Ótimo custo-benefício! O Prato Feito é bem servido e a comida tem aquele gostinho caseiro. O café depois do almoço é muito bom. O espaço é simples mas limpo e organizado. Atendimento nota 10!",
        "data": "Março 2026",
        "tipo": "Refeição no local · Almoço",
        "notas": {"comida": 5, "servico": 5, "ambiente": 4}
    },
]


# ---------- Informações do Restaurante ----------
INFO_RESTAURANTE = {
    "nome": "Novo Farol da Barra",
    "endereco": "Av. Antonelo da Messina, 605 - Sítio do Piqueri, São Paulo - SP, 02318-000",
    "telefone": "(11) 98310-1173",
    "telefone_fixo": "(11) 2242-9812",
    "instagram": "@novofaroldabarra",
    "instagram_url": "https://instagram.com/novofaroldabarra",
    "whatsapp": "5511983101173",
    "horario": "Segunda a Domingo — 08:00 às 22:00",
    "horarios": [
        {"dia": "Segunda-feira", "hora": "08:00 – 22:00"},
        {"dia": "Terça-feira", "hora": "08:00 – 22:00"},
        {"dia": "Quarta-feira", "hora": "08:00 – 22:00"},
        {"dia": "Quinta-feira", "hora": "08:00 – 22:00"},
        {"dia": "Sexta-feira", "hora": "08:00 – 22:00"},
        {"dia": "Sábado", "hora": "08:00 – 22:00"},
        {"dia": "Domingo", "hora": "08:00 – 22:00"},
    ],
    "acessibilidade": [
        {"icone": "fa-assistive-listening-systems", "texto": "Aro de indução magnética"},
        {"icone": "fa-wheelchair", "texto": "Assento com acessibilidade para cadeira de rodas"},
        {"icone": "fa-restroom", "texto": "Banheiro com acessibilidade para cadeira de rodas"},
        {"icone": "fa-deaf", "texto": "Dispositivos para auxílio a deficientes auditivos"},
        {"icone": "fa-door-open", "texto": "Entrada com acessibilidade para cadeira de rodas"},
        {"icone": "fa-parking", "texto": "Estacionamento com acessibilidade para cadeira de rodas"},
    ],
    "servicos": [
        {"icone": "fa-box", "texto": "Entrega sem contato"},
        {"icone": "fa-motorcycle", "texto": "Entrega"},
        {"icone": "fa-shopping-bag", "texto": "Para viagem"},
        {"icone": "fa-utensils", "texto": "Refeição no local"},
    ],
    "destaques": [
        {"icone": "fa-coffee", "texto": "Ótimo café"},
    ],
    "bom_para": [
        {"icone": "fa-sun", "texto": "Almoço"},
        {"icone": "fa-user", "texto": "Comer a sós"},
    ],
    "opcoes_menu": [
        {"icone": "fa-wine-glass-alt", "texto": "Bebidas alcoólicas"},
        {"icone": "fa-glass-whiskey", "texto": "Bebidas destiladas"},
        {"icone": "fa-coffee", "texto": "Café"},
        {"icone": "fa-beer", "texto": "Cerveja"},
        {"icone": "fa-concierge-bell", "texto": "Porções pequenas"},
        {"icone": "fa-bolt", "texto": "Refeição rápida"},
    ],
    "opcoes_refeicao": [
        {"icone": "fa-sun", "texto": "Almoço"},
        {"icone": "fa-ice-cream", "texto": "Sobremesa"},
        {"icone": "fa-chair", "texto": "Lugar para sentar"},
    ],
    "comodidades": [
        {"icone": "fa-restroom", "texto": "Banheiro"},
        {"icone": "fa-glass-martini-alt", "texto": "Bar no local"},
        {"icone": "fa-wifi", "texto": "Wi-Fi"},
        {"icone": "fa-wifi", "texto": "Wi-Fi gratuito"},
    ],
    "ambiente": [
        {"icone": "fa-couch", "texto": "Casual"},
        {"icone": "fa-spa", "texto": "Tranquilo"},
    ],
    "publico": [
        {"icone": "fa-home", "texto": "Ambiente familiar"},
        {"icone": "fa-users", "texto": "Grupos"},
    ],
    "pagamentos": [
        {"icone": "fa-credit-card", "texto": "Cartão de crédito"},
        {"icone": "fa-credit-card", "texto": "Cartão de débito"},
        {"icone": "fa-mobile-alt", "texto": "Pagamento por NFC"},
    ],
    "criancas": [
        {"icone": "fa-child", "texto": "Bom para ir com crianças"},
    ],
}


@app.route('/')
def index():
    """Página principal do restaurante."""
    return render_template(
        'index.html',
        cardapio=CARDAPIO_SEMANAL,
        avaliacoes=AVALIACOES,
        info=INFO_RESTAURANTE,
    )


if __name__ == '__main__':
    app.run(debug=True)
