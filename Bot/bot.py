from datetime import datetime, timedelta, timezone
import discord
from discord.ext import commands, tasks
import os
import wikipedia
from flask import Flask
import threading
import traceback

# ========= VARIÁVEL DE AMBIENTE =========
TOKEN = os.getenv("DISCORD_TOKEN")

# ========= CONFIGURAÇÕES DO BOT =========
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Dicionário que guarda a última vez que cada usuário falou
last_activity = {}

# ========= EVENTOS =========
@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    print("📡 Intents ativas:")
    print(f"  - message_content: {intents.message_content}")
    print(f"  - members: {intents.members}")
    print(f"  - guilds: {intents.guilds}")
    print("📜 Comandos carregados:", [c.name for c in bot.commands])

    await bot.change_presence(
        activity=discord.Game(
            name="👠 Administrando o glamour da Mansão das Coelhinhas ✨"
        )
    )

    if not check_inactive_members.is_running():
        check_inactive_members.start()
        print("🕒 Loop de verificação de inatividade iniciado!")


@bot.event
async def on_message(message):
    if message.author.bot:
        return

    try:
        print(f"💬 Mensagem recebida de {message.author}: {message.content}")
        last_activity[message.author.id] = datetime.now(timezone.utc)
    except Exception as e:
        print(f"⚠️ Erro ao registrar atividade: {e}")
    finally:
        try:
            await bot.process_commands(message)
        except Exception as e:
            print(f"⚠️ Erro ao processar comandos: {e}")
            traceback.print_exception(type(e), e, e.__traceback__)

# ========= TAREFA DE INATIVIDADE =========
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
                        title="🌸 Olá, Coelhinha! Sentimos sua falta!",
                        description=(
                            f"Olá, **{member.name}**! 🐰💖\n\n"
                            "A **Mansão das Coelhinhas** não é a mesma sem você 😢\n"
                            "Volte para bater papo, rir e se divertir com a gente!\n"
                            "Tem muita fofura e novidades esperando por você ✨"
                        ),
                        color=discord.Color.from_rgb(255, 192, 203),
                    )
                    embed.set_image(
                        url="https://media1.tenor.com/m/xH5-4j7nLh8AAAAd/regina-george.gif"
                    )
                    embed.set_footer(
                        text="Cada coelhinha faz a mansão mais especial 💖"
                    )
                    await dm.send(embed=embed)
                    print(f"📨 Enviado convite de retorno para {member.name}")
                except discord.Forbidden:
                    print(
                        f"❌ Não consegui enviar DM para {member.name} (mensagens bloqueadas)."
                    )
                except Exception as e:
                    print(f"⚠️ Erro ao enviar DM para {member.name}: {e}")

# ========= COMANDOS =========
@bot.command(name="ping")
async def ping(ctx):
    """Comando de teste"""
    print("🏓 Comando !ping recebido")
    await ctx.send("🏓 Pong!")

@bot.command(name="testar_dm")
async def testar_dm(ctx, member: discord.Member):
    """Envia DM de teste para o membro"""
    print(f"✉️ Comando !testar_dm executado para {member}")
    try:
        dm = await member.create_dm()
        embed = discord.Embed(
            title="🌸 Olá, Coelhinha! Sentimos sua falta!",
            description=(
                f"Olá, **{member.name}**! 🐰💖\n\n"
                "A **Mansão das Coelhinhas** não é a mesma sem você 😢\n"
                "Volte para bater papo, rir e se divertir com a gente!\n"
                "Tem muita fofura e novidades esperando por você ✨"
            ),
            color=discord.Color.from_rgb(255, 192, 203),
        )
        embed.set_image(url="https://c.tenor.com/xH5-4j7nLh8AAAAd/tenor.gif")
        embed.set_footer(text="Cada coelhinha faz a mansão mais especial 💖")
        await dm.send(embed=embed)
        await ctx.send(f"📨 Mensagem de teste enviada para {member.mention} com sucesso!")
    except Exception as e:
        print(f"⚠️ Erro no comando !testar_dm: {e}")
        traceback.print_exception(type(e), e, e.__traceback__)
        await ctx.send(f"❌ Ocorreu um erro ao enviar a DM: {e}")

# ========= WIKIPÉDIA =========
wikipedia.set_lang("pt")

@bot.command(name="wiki")
async def wiki(ctx, *, termo: str):
    print(f"🔎 Comando !wiki executado para termo: {termo}")
    try:
        resumo = wikipedia.summary(termo, sentences=3)
        pagina = wikipedia.page(termo)
        embed = discord.Embed(
            title=f"📘 Resultado da Wikipédia: {pagina.title}",
            description=resumo,
            color=discord.Color.blurple(),
        )
        embed.add_field(name="🔗 Leia mais:", value=pagina.url, inline=False)
        embed.set_footer(
            text="Fonte: Wikipédia",
            icon_url="https://upload.wikimedia.org/wikipedia/commons/6/63/Wikipedia-logo.png",
        )
        await ctx.send(embed=embed)
    except wikipedia.exceptions.DisambiguationError as e:
        await ctx.send(
            f"⚠️ O termo **{termo}** é ambíguo. Tente ser mais específico!\nExemplos: {', '.join(e.options[:5])}"
        )
    except wikipedia.exceptions.PageError:
        await ctx.send(f"❌ Não encontrei resultados para **{termo}**.")
    except Exception as err:
        print(f"⚠️ Erro no comando !wiki: {err}")
        traceback.print_exception(type(err), err, err.__traceback__)
        await ctx.send(f"⚠️ Ocorreu um erro ao pesquisar: {err}")

# ========= MODERAÇÃO =========
@bot.command(name="clear")
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 5):
    print(f"🧹 Comando !clear chamado com {amount}")
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"🧹 {amount} mensagens foram apagadas!", delete_after=5)

@bot.command(name="kick")
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason=None):
    print(f"👢 Comando !kick usado em {member}")
    await member.kick(reason=reason)
    await ctx.send(f"👢 {member.mention} foi expulso! Motivo: {reason or 'não especificado'}")

@bot.command(name="ban")
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason=None):
    print(f"🔨 Comando !ban usado em {member}")
    await member.ban(reason=reason)
    await ctx.send(f"🔨 {member.mention} foi banido! Motivo: {reason or 'não especificado'}")

# ========= TRATAMENTO DE ERROS =========
@bot.event
async def on_command_error(ctx, error):
    print(f"❌ Erro detectado: {error}")
    traceback.print_exception(type(error), error, error.__traceback__)
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("🚫 Você não tem permissão para usar este comando.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("⚠️ Faltando argumento no comando.")
    elif isinstance(error, commands.CommandNotFound):
        return
    else:
        await ctx.send(f"❌ Ocorreu um erro: {error}")

# ========= SERVIDOR WEB PARA UPTIME =========
app = Flask("")

@app.route("/")
def home():
    return "Bot online ✅"

def run():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

threading.Thread(target=run).start()

# ========= INICIAR =========
if __name__ == "__main__":
    if not TOKEN:
        print("❌ ERRO: Variável DISCORD_TOKEN não encontrada.")
    else:
        bot.run(TOKEN)
