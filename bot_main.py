import os
import threading
import discord
from discord.ext import commands, tasks
from datetime import datetime, timedelta, timezone
from flask import Flask

# ========== CONFIGURAÇÕES DO DISCORD ==========
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Dicionário para rastrear última atividade dos membros
last_activity = {}

# ========== EVENTOS DO BOT ==========
@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    await bot.change_presence(activity=discord.Game(name="👠 Administrando o glamour da Mansão das Coelhinhas ✨"))
    if not check_inactive_members.is_running():
        check_inactive_members.start()
        print("🕒 Loop de verificação de inatividade iniciado!")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    last_activity[message.author.id] = datetime.now(timezone.utc)
    await bot.process_commands(message)

# ========== LOOP DE INATIVIDADE ==========
@tasks.loop(hours=1)
async def check_inactive_members():
    now = datetime.now(timezone.utc)
    inactivity_limit = timedelta(days=3)

    for guild in bot.guilds:
        for member in guild.members:
            if member.bot:
                continue
            last_active = last_activity.get(member.id)
            if not last_active:
                continue
            if (now - last_active) > inactivity_limit:
                try:
                    dm = await member.create_dm()
                    embed = discord.Embed(
                        title="💬 Sentimos sua falta no servidor!",
                        description=(
                            f"Olá, **{member.name}**! 👋\n\n"
                            "Percebemos que você anda sumido 😅\n"
                            f"O pessoal do **{guild.name}** sente sua falta!\n\n"
                            "✨ Venha conversar e se divertir conosco!"
                        ),
                        color=discord.Color.blurple()
                    )
                    embed.set_image(url="https://media.tenor.com/RZ2bT2Zt5x4AAAAC/waving-hi.gif")
                    embed.set_footer(text="Sua presença faz o servidor mais divertido 💜")
                    await dm.send(embed=embed)
                    print(f"📨 Enviado convite para {member.name}")
                except discord.Forbidden:
                    print(f"❌ Não consegui enviar DM para {member.name} (bloqueado).")

# ========== COMANDOS EXEMPLO ==========
@bot.command(name="mensagem")
async def mensagem(ctx):
    embed = discord.Embed(
        title="💬 Mensagem personalizada!",
        description="Este é um exemplo de **mensagem com Embed**!",
        color=discord.Color.blue()
    )
    await ctx.send(embed=embed)

# ========== FLASK PARA PING ==========
app = Flask("")

@app.route("/")
def home():
    return "Bot está online ✅"

def run_flask():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

threading.Thread(target=run_flask).start()

# ========== INICIAR BOT ==========
bot.run(TOKEN)
