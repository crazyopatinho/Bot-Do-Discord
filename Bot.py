import discord
import random

# Lista de mensagens armazenadas (55 opções)
mensagens = [
    "Pitbull", "Voce é lindo", "Oi", "Bra", "Siloos.",
    "Força", "Alegria", "Samba", "Energia", "Vitória",
    "Coragem", "Amizade", "Respeito", "Saudade", "Festa",
    "Luz", "Esperança", "Paz", "Amor", "Riso",
    "Trabalho", "Sucesso", "Foco", "União", "Liberdade",
    "Sonho", "Futuro", "Natureza", "Coração", "Vida",
    "Cultura", "Arte", "Música", "Dança", "Aleluia",
    "Gratidão", "Confiança", "Humildade", "Carinho", "Beleza",
    "Alegrar", "Motivação", "Aprendizado", "Conhecimento", "Sabedoria",
    "Calma", "Sorriso", "Brilho", "Estrela", "Sol",
    "Lua", "Mar", "Terra", "Chuva", "Flores",
    "Raiz", "Céu"
]

# Variável para guardar a última mensagem enviada
ultima_mensagem = None

# Configuração do bot
intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
intents.dm_messages = True  # habilita mensagens privadas (PV)

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Bot {client.user} está online!')

@client.event
async def on_message(message):
    global ultima_mensagem

    # Ignora mensagens do próprio bot
    if message.author == client.user:
        return

    # Só responde em mensagens privadas (DM/PV)
    if isinstance(message.channel, discord.DMChannel):
        # Escolhe uma mensagem diferente da última
        opcoes = [m for m in mensagens if m != ultima_mensagem]
        resposta = random.choice(opcoes)

        # Atualiza última mensagem
        ultima_mensagem = resposta

        # Envia resposta
        await message.channel.send(resposta)

# Substitua pelo token do seu bot
client.run("SEU_TOKEN_AQUI")
