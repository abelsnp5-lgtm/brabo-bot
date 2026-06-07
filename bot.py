#!/usr/bin/env python3
import discord
import asyncio
import random
import json
from datetime import datetime, timedelta
import os

TOKEN = os.getenv("DISCORD_TOKEN")

CANAL_FEEDBACK_ID = 879890711284170803
CANAL_VENDAS_ID = 1513127798753984622

# ─── NOMES E HANDLES ────────────────────────────────────
nomes = [
    "Ana Carolina", "Pedro Henrique", "Mariana Costa", "Lucas Oliveira",
    "Juliana Santos", "Rafael Almeida", "Camila Souza", "Felipe Silva",
    "Amanda Rocha", "Gabriel Fernandes", "Larissa Martins", "Diego Pereira",
    "Beatriz Lima", "Vinícius Barbosa", "Isabela Gomes", "Thiago Correia",
    "Letícia Dias", "Bruno Teixeira", "Vitória Nunes", "Eduardo Ribeiro",
    "Sofia Alves", "Matheus Cardoso", "Giovanna Melo", "João Vitor",
    "Laura Campos", "Gustavo Lima", "Manuela Dias", "Caio Oliveira",
    "Bianca Rocha", "Felipe Augusto", "Livia Martins", "Ryan Silva",
    "Clara Nunes", "Enzo Gabriel", "Maria Julia", "Luan Pereira",
    "Isadora Freitas", "Kaique Santos", "Valentina Souza", "Igor Almeida",
    "Evelyn Costa", "Davi Lucca", "Heloisa Campos", "Murilo Rocha",
    "Esther Oliveira", "Breno Silva", "Lavínia Dias", "Leonardo Alves",
    "Cecília Santos", "Noah Lima", "Alice Ferreira", "Heitor Souza",
    "Lara Barbosa", "Samuel Pereira", "Valentina Rocha", "Bryan Martins",
    "Helena Teixeira", "Arthur Costa", "Lívia Oliveira", "Rafael Cunha",
    "Maitê Rodrigues", "Théo Carvalho", "Maria Clara Nunes", "Antonio Lopes",
    "Chloe Batista", "Benjamin Moreira", "Sophie Costa", "Henrique Barros",
    "Isis Almeida", "Nicolas Freitas", "Elisa Rocha", "Gael Martins",
    "Ayla Oliveira", "Lorenzo Dias", "Maya Santos", "Pietro Souza",
    "Luna Barbosa", "Levi Alves", "Maria Cecilia", "Theo Costa",
    "Stella Lima", "Gustavo Henrique", "Olivia Pereira", "Pedro Lucas",
    "Maya Fernandes", "Lucca Ribeiro", "Liz Oliveira", "Bento Silva",
]

handles = [
    "@anacarolinastore", "@pedrohen_shop", "@mari_costa_lp", "@lucas_oliv_br",
    "@ju_santosfashion", "@rafa_almeida_buy", "@camisouza_moda", "@felipesilva_shop",
    "@mandy_rocha_loja", "@gab_fernandes_br", "@larimartins_vip", "@diegopereiramodas",
    "@bialima_stores", "@vini_barbosa_shop", "@belagomes_oficial", "@thicorreia_loja",
    "@ledias_store", "@brunotex_shop", "@vitoria_nunes_moda", "@duda_ribeiro_loja",
    "@sofialves_shop", "@matcardoso_br", "@gimelo_ofc", "@jvitor_br_",
    "@lauracampos_vip", "@gulima_store", "@manudias_by", "@caiooliveira_moda",
    "@birocha_shop", "@felipeaugusto_", "@liviamarttins", "@ryansilva_br",
    "@claranunes_store", "@enzogabriel_ofc", "@majulialoja", "@luanpereira_shop",
    "@isadorafreitas", "@kaiquesantos_br", "@valentinasouza_", "@igoralmeida_shop",
    "@evelyncosta_ofc", "@davilucca_br", "@helocampos_shop", "@murilorocha_br",
    "@esteroliveira_", "@brenosilva_shop", "@laviniadias_by", "@leoalves_shop",
    "@ceciliasantos_", "@noahl_br", "@aliceferreira_vip", "@heitersouza_moda",
    "@larabarbosa_shop", "@samuelpereira_br", "@valentinarocha_", "@bryanmar_br",
    "@helena_teixeira", "@arthurcosta_ofc", "@liviaoliveira_", "@rafaelcunha_br",
    "@maitrodrigues_", "@theocarvalho_br", "@mariaclara_nunes", "@antoniolopes_",
    "@chloebatista_ofc", "@benjaminmoreira", "@sophiecosta_shop", "@henriquebarros",
    "@isalmeida_shop", "@nicolasfreitas_br", "@elisarocha_loja", "@gaelmartins_br",
    "@aylaoliveira_vip", "@lorenzodias_shop", "@mayasantos_br", "@pietrosouza_moda",
    "@lunabarbosa_store", "@levialves_br", "@mcecilia_shop", "@theocosta_vip",
    "@stellalima_ofc", "@gustavohenrique_", "@oliviapereira_br", "@pedrolucas_shop",
    "@mayafernandes_", "@luccaribeiro_br", "@lizoliveira_moda", "@bentosilva_shop",
]

# ─── FEEDBACKS ──────────────────────────────────────────
feedbacks_cheat = [
    "tropa akaka, funciona dms 🔥",
    "testei e to usando, mt bom msm",
    "so veio o link mas instalei td certo",
    "tava cm medo de ser golpe mas n era akaka",
    "upou meu elo slc, funcionando dms",
    "ja ta rodando aqui, so sucesso",
    "config foi facil, so seguir o tutorial",
    "funciona 100%, testado e aprovado",
    "crl que dlc, instalei e rodou de primeira",
    "mano q loucura, testei agr e ta top dms",
    "veio o tutorial certo, instalei e ja fui testar",
    "rodou liso, sem crash nem nd, brabo",
    "demorou pra vir o link mas dps q veio foi suave",
    "funcionando dms, 0 erro ate agr",
    "mlk q bagulho doido akaka, recomendo",
    "instalei no meu pc e rodou de boa",
    "achei q n ia funcionar mas funcionou sfd akaka",
    "valeu a pena o investimento, to usando td dia",
]

feedbacks_conta = [
    "conta veio certinha, loguei e ta td la",
    "troquei a senha e ja to usando, vlw",
    "crl veio td os itens msm, brabo dms",
    "subi de rank ja akaka, so sucesso",
    "conta limpa, sem restricao, td ok",
    "veio o email tbm, consegui trocar td",
    "conta veio td certa, testei e ta td la",
    "logou de primeira sem erro, vlw msm",
    "jogo a 1 semana e ta td certo",
    "veio com os boneco td, brabo dms",
    "conta lacrada, sem nada de restricao",
    "comprei e recebi rapidao, ja to usando",
]

feedbacks_servico = [
    "assinatura ja ta ativa, vlw dms",
    "caiu na conta ja akaka, uso liberado",
    "ta funcionando de boa, recomendo",
    "rapido dms, ja to usando aqui",
    "chegou o acesso td certo",
    "serviço ativado rapidao, so sucesso",
    "usei e ta funcionando perfeitokkkk",
    "recomendo dms, entrega rapida e funciona",
]

feedbacks_geral = [
    "chegou td certinho obg viu 😍",
    "simplesmente mt top, amei dms",
    "qualidade mt boa, recomendo dmss 🔥",
    "atendimento nota 10 mt obrigada",
    "ja to comprando dnv akakak amei",
    "rapido dms, entrega frenetica slc",
    "melhor loja do discord msm, confiavel",
    "comprei por indicacao e n me arrependi",
    "nossa mt bom, melhor q esperava",
    "2 vez comprando aqui, sempre certo",
    "vou passar o zap pra geral akaka",
    "crl muito bom msm, passou das expectativas",
    "fechou td certinho, recomendo de mais",
    "chegou de boa, testei e funciona perfeitokkkk",
    "mdss amei, veio td certinho obg",
    "obg pela dica, realmente é bom msm",
    "ate q enfim akkaka, mas valeu a pena",
    "mano veio td certo, testei e ta funcionando",
    "parabens loja, melhor q comprei ate hj",
    "recomendo dms, é confiavel sss",
    "comprei e n me arrependi, top dnv",
    "so veio faltando uma coisinha mas resolvemoss",
    "demorou um pouco mas chegou td certoo",
]

# ─── PRODUTOS DA SUA LOJA ───────────────────────────────
produtos = [
    ("🎯 Aim Color Valorant", "R$ 25,00", "cheat"),
    ("🎯 Esp + Aim Valorant", "R$ 45,00", "cheat"),
    ("🎯 Skin Changer Valorant", "R$ 35,00", "cheat"),
    ("🎯 Painel Private Valorant", "R$ 70,00", "cheat"),
    ("🎮 Conta Rockstar", "R$ 20,00", "conta"),
    ("🎮 GTA 5 Instalável", "R$ 35,00", "conta"),
    ("🎮 Free Fire Android", "R$ 20,00", "cheat"),
    ("🎮 Free Fire Emulador", "R$ 30,00", "cheat"),
    ("🎮 Free Fire iPhone/iOS", "R$ 40,00", "cheat"),
    ("🎮 Free Fire Bypass", "R$ 15,00", "cheat"),
    ("💻 Spoofer HG", "R$ 50,00", "cheat"),
    ("💻 Spoofer Ghost", "R$ 55,00", "cheat"),
    ("💻 Spoofer Mystic", "R$ 60,00", "cheat"),
    ("💻 Dyck Spoofer", "R$ 45,00", "cheat"),
    ("💻 Elysium Spoofer", "R$ 65,00", "cheat"),
    ("📁 HG Menu", "R$ 40,00", "cheat"),
    ("📁 Mystic Menu", "R$ 50,00", "cheat"),
    ("📁 Ghost External", "R$ 45,00", "cheat"),
    ("🎯 Cheat Point Blank", "R$ 30,00", "cheat"),
    ("🔧 FiveM Bypass", "R$ 25,00", "cheat"),
    ("📺 Netflix (Mensal)", "R$ 15,00", "servico"),
    ("📺 Crunchyroll (Mensal)", "R$ 12,00", "servico"),
    ("🤖 Chat GPT (Premium)", "R$ 20,00", "servico"),
    ("🔫 Conta PB - Segundo Tenente", "R$ 50,00", "conta"),
    ("🔫 Conta PB - Tenente Coronel", "R$ 80,00", "conta"),
    ("🔫 Conta PB - Major", "R$ 120,00", "conta"),
    ("🔫 Conta PB - Coronel", "R$ 200,00", "conta"),
]

# Dias da semana em português
dias_semana = [
    "segunda-feira", "terça-feira", "quarta-feira", 
    "quinta-feira", "sexta-feira", "sábado", "domingo"
]

# Controle pra nao repetir pessoa e produto
usados_hoje = {"pessoas": [], "produtos": []}

def limpar_usados():
    usados_hoje["pessoas"] = []
    usados_hoje["produtos"] = []

def escolher_pessoa():
    disponiveis = [i for i in range(len(nomes)) if i not in usados_hoje["pessoas"]]
    if len(disponiveis) < 5:
        limpar_usados()
        disponiveis = list(range(len(nomes)))
    escolha = random.choice(disponiveis)
    usados_hoje["pessoas"].append(escolha)
    return nomes[escolha], handles[escolha]

def escolher_produto():
    disponiveis = [i for i in range(len(produtos)) if i not in usados_hoje["produtos"]]
    if len(disponiveis) < 3:
        usados_hoje["produtos"] = []
        disponiveis = list(range(len(produtos)))
    escolha = random.choice(disponiveis)
    produto, valor, categoria = produtos[escolha]
    return produto, valor, categoria

def escolher_feedback(categoria):
    chance_especifico = 85
    if random.randint(1, 100) <= chance_especifico:
        if categoria == "cheat":
            return random.choice(feedbacks_cheat)
        elif categoria == "conta":
            return random.choice(feedbacks_conta)
        elif categoria == "servico":
            return random.choice(feedbacks_servico)
    return random.choice(feedbacks_geral)

def sortear_estrelas():
    num = random.randint(1, 100)
    if num <= 70:
        return "⭐⭐⭐⭐⭐", "5/5"
    elif num <= 95:
        return "⭐⭐⭐⭐", "4/5"
    else:
        return "⭐⭐⭐", "3/5"

def formatar_data_hora(data):
    """Formata a data bonitinho: domingo, 7 de junho de 2026 às 06:32"""
    dia_semana = dias_semana[data.weekday()]
    dia = data.day
    mes = [
        "janeiro", "fevereiro", "março", "abril", "maio", "junho",
        "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"
    ][data.month - 1]
    ano = data.year
    hora = data.strftime("%H:%M")
    return f"{dia_semana}, {dia} de {mes} de {ano} às {hora}"

def sortear_quantidade():
    """1 a 3 itens"""
    return random.choices([1, 2, 3], weights=[70, 20, 10])[0]

# ─── INTENTS ────────────────────────────────────────────
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# Cache de membros do servidor
membros_cache = []

@client.event
async def on_ready():
    print(f"\n{'='*50}")
    print(f"✅ Bot logado como: {client.user}")
    print(f"📡 Servidor: {client.guilds[0].name}")
    
    # Pega todos os membros do servidor pra poder marcar
    guild = client.guilds[0]
    async for member in guild.fetch_members():
        if not member.bot:  # Ignora bots
            membros_cache.append(member)
    
    canal_feedback = client.get_channel(CANAL_FEEDBACK_ID)
    canal_vendas = client.get_channel(CANAL_VENDAS_ID)
    
    print(f"📝 Canal Feedback: #{canal_feedback.name}")
    print(f"🛒 Canal Vendas: #{canal_vendas.name}")
    print(f"👥 {len(membros_cache)} membros encontrados para marcação")
    print(f"⏱  Intervalo: 1h30 a 3h entre cada ciclo")
    print(f"👤  {len(nomes)} nomes de clientes")
    print(f"📦  {len(produtos)} produtos na loja")
    print(f"❌ Pressione Ctrl+C para parar.")
    print(f"{'='*50}\n")
    
    await asyncio.gather(loop_principal(canal_feedback, canal_vendas))

def marcar_pessoa_aleatoria():
    """Marca uma pessoa real do servidor no chat"""
    if membros_cache:
        return random.choice(membros_cache).mention
    return "@cliente"

async def loop_principal(canal_feedback, canal_vendas):
    """Loop principal profissional"""
    ciclo = 0
    
    while True:
        ciclo += 1
        
        # 1️⃣ ESCOLHER PESSOA E PRODUTO
        nome, handle = escolher_pessoa()
        produto, valor, categoria = escolher_produto()
        
        # Escolhe quantos itens a pessoa comprou
        qtd = sortear_quantidade()
        
        # Pega o horário atual formatado bonitinho
        agora = datetime.now()
        data_formatada = formatar_data_hora(agora)
        
        # Escolhe uma pessoa real pra marcar (ou usa o handle)
        pessoa_marcada = marcar_pessoa_aleatoria()
        
        # 2️⃣ ENVIAR VENDA - FORMATO BONITINHO
        embed_venda = discord.Embed(
            title="<a:Verificado:1319474863840825455> **COMPRA APROVADA - BRABO STORE**",
            description=f"Olá {pessoa_marcada}, sua compra foi aprovada com sucesso! 🎉",
            color=discord.Color.from_rgb(0, 255, 100),
            timestamp=agora
        )
        
        # Adiciona os fields no formato que você pediu
        embed_venda.add_field(
            name="👤 | Comprador",
            value=f"{handle} - {nome}",
            inline=False
        )
        
        embed_venda.add_field(
            name="📅 | Data da Compra",
            value=data_formatada,
            inline=False
        )
        
        # Produtos comprados (com quantidade)
        produtos_comprados = f"{qtd}x {produto}"
        # As vezes compra mais de um produto diferente
        if random.randint(1, 100) <= 20 and len(produtos) > 1:
            p2, v2, c2 = random.choice(produtos)
            if (produto, valor) != (p2, v2):
                qtd2 = random.randint(1, 2)
                produtos_comprados += f"\n{qtd2}x {p2}"
        
        embed_venda.add_field(
            name="🛒 | Produtos Comprados",
            value=produtos_comprados,
            inline=False
        )
        
        embed_venda.add_field(
            name="💰 | Valor Pago",
            value=valor,
            inline=True
        )
        
        embed_venda.add_field(
            name="⭐ | Avaliação",
            value="Nenhuma avaliação",
            inline=True
        )
        
        embed_venda.set_footer(
            text="Brabo Store • Compra confirmada ✅",
            icon_url="https://cdn.discordapp.com/emojis/1319474863840825455.png"
        )
        
        await canal_vendas.send(embed=embed_venda)
        print(f"[VENDA #{ciclo}] {handle} ({nome}) - {qtd}x {produto} - {valor}")
        
        # 3️⃣ DECIDIR SE VAI TER FEEDBACK
        if random.randint(1, 100) <= 60:
            espera_feedback = random.randint(60, 600)
            print(f"     ⏳ Feedback da {handle} em {espera_feedback//60}min...")
            await asyncio.sleep(espera_feedback)
            
            texto_feedback = escolher_feedback(categoria)
            estrelas, avaliacao = sortear_estrelas()
            
            embed_feedback = discord.Embed(
                title="📝 NOVO FEEDBACK!",
                description=f"**{handle}** ({nome}) comprou **{qtd}x {produto}** e avaliou!",
                color=discord.Color.green(),
                timestamp=datetime.now()
            )
            embed_feedback.add_field(
                name="💬 Comentário",
                value=f"*\"{texto_feedback}\"*",
                inline=False
            )
            embed_feedback.add_field(
                name="⭐ Avaliação",
                value=f"{estrelas} ({avaliacao})",
                inline=True
            )
            embed_feedback.set_footer(text="Brabo Store • Cliente verificou o produto ✅")
            
            await canal_feedback.send(embed=embed_feedback)
            print(f"[FEEDBACK #{ciclo}] {handle} - \"{texto_feedback[:50]}...\" - {avaliacao}")
        else:
            print(f"     ⏭️  Feedback da {handle} ficou pra depois (simulado)")
        
        # 4️⃣ ESPERAR PROXIMO CICLO
        if ciclo % 5 == 0:
            intervalo_prox = random.randint(1800, 3600)
            print(f"\n⏱  Próxima venda em {intervalo_prox//60}min (movimento extra)")
        else:
            intervalo_min = 5400
            intervalo_max = 10800
            intervalo_prox = random.randint(intervalo_min, intervalo_max)
            h = intervalo_prox // 3600
            m = (intervalo_prox % 3600) // 60
            print(f"\n⏱  Próxima venda em {h}h{m:02d}min")
        
        await asyncio.sleep(intervalo_prox)

client.run(TOKEN)