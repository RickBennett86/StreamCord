from datetime import datetime, timedelta, timezone
import discord
from discord.ext import commands, tasks


# ========== CONFIGURAÇÕES ==========
TOKEN = "TOKEN_DO_SEU_BOT_AQUI"

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Dicionário que guarda a última vez que cada usuário falou
last_activity = {}

# ========== EVENTOS ==========
@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    await bot.change_presence(activity=discord.Game(name=" 👠 Administrando o glamour da Mansão das Coelhinhas ✨ "))

    # Inicia a verificação de inatividade se ainda não estiver rodando
    if not check_inactive_members.is_running():
        check_inactive_members.start()
        print("🕒 Loop de verificação de inatividade iniciado!")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    last_activity[message.author.id] = datetime.now(timezone.utc)
    await bot.process_commands(message)

# ========== TAREFA DE VERIFICAÇÃO ==========
@tasks.loop(hours=1)
async def check_inactive_members():
    now = datetime.now(timezone.utc)
    inactivity_limit = timedelta(days=3)  # 3 dias sem falar

    for guild in bot.guilds:
        for member in guild.members:
            if member.bot:
                continue

            last_active = last_activity.get(member.id)

            if not last_active:
                continue  # ignora quem nunca mandou mensagem

            if (now - last_active) > inactivity_limit:
                try:
                    dm = await member.create_dm()

                    embed = discord.Embed(
                        title="💬 Sentimos sua falta no servidor!",
                        description=(
                            f"Olá, **{member.name}**! 👋\n\n"
                            "Percebemos que você anda um pouco sumido ultimamente 😅\n"
                            f"O pessoal do **{guild.name}** sente sua falta!\n\n"
                            "✨ Venha conversar, participar das discussões e se divertir com a gente!\n"
                            "Sempre tem algo novo acontecendo por lá 😄"
                        ),
                        color=discord.Color.blurple()
                    )

                    embed.set_image(url="https://media.tenor.com/RZ2bT2Zt5x4AAAAC/waving-hi.gif")
                    embed.set_footer(text="Sua presença faz o servidor mais divertido 💜")

                    await dm.send(embed=embed)
                    print(f"📨 Enviado convite de retorno para {member.name}")

                except discord.Forbidden:
                    print(f"❌ Não consegui enviar DM para {member.name} (mensagens bloqueadas).")

# ========== COMANDOS ==========
@bot.command(name="mensagem")
async def mensagem(ctx):
    embed = discord.Embed(
        title="💬 Mensagem personalizada!",
        description="Este é um exemplo de **mensagem com Embed**!\n\nVocê pode adicionar **texto, imagens e GIFs**.",
        color=discord.Color.blue()
    )
    embed.set_image(url="https://media.tenor.com/bCfpwMjfAi0AAAAC/cat-typing.gif")
    embed.set_footer(text=f"Enviado por {ctx.author}", icon_url=ctx.author.avatar.url)
    await ctx.send(embed=embed)

@bot.command(name="testar_dm")
async def testar_dm(ctx, member: discord.Member):
    dm = await member.create_dm()

    embed = discord.Embed(
        title="💬 Teste de mensagem privada!",
        description=(
            f"Oi, **{member.name}**! 👋\n\n"
            "Esta é uma **mensagem de teste** enviada pelo bot.\n"
            "Se você recebeu, significa que o envio de DM está funcionando ✅"
        ),
        color=discord.Color.green()
    )
    embed.set_image(url="https://media.tenor.com/bCfpwMjfAi0AAAAC/cat-typing.gif")
    embed.set_footer(text="Teste de mensagem privada concluído com sucesso 🧩")

    await dm.send(embed=embed)
    await ctx.send(f"📨 Mensagem de teste enviada para {member.mention} com sucesso!")

import wikipedia

# Define o idioma padrão das buscas (pt para português)
wikipedia.set_lang("pt")

@bot.command(name="wiki")
async def wiki(ctx, *, termo: str):
    """Pesquisa um termo na Wikipédia e envia um resumo"""
    try:
        resumo = wikipedia.summary(termo, sentences=3)
        pagina = wikipedia.page(termo)
        
        embed = discord.Embed(
            title=f"📘 Resultado da Wikipédia: {pagina.title}",
            description=resumo,
            color=discord.Color.blurple()
        )
        embed.add_field(name="🔗 Leia mais:", value=pagina.url, inline=False)
        embed.set_footer(text="Fonte: Wikipédia", icon_url="https://upload.wikimedia.org/wikipedia/commons/6/63/Wikipedia-logo.png")

        await ctx.send(embed=embed)

    except wikipedia.exceptions.DisambiguationError as e:
        await ctx.send(f"⚠️ O termo **{termo}** é ambíguo. Tente ser mais específico!\nExemplos: {', '.join(e.options[:5])}")
    except wikipedia.exceptions.PageError:
        await ctx.send(f"❌ Não encontrei resultados para **{termo}**.")
    except Exception as err:
        await ctx.send(f"⚠️ Ocorreu um erro ao pesquisar: {err}")

# ========== MODERAÇÃO ==========
@bot.command(name="clear")
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 5):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"🧹 {amount} mensagens foram apagadas!", delete_after=5)

@bot.command(name="kick")
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason=None):
    await member.kick(reason=reason)
    await ctx.send(f"👢 {member.mention} foi expulso! Motivo: {reason or 'não especificado'}")

@bot.command(name="ban")
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason=None):
    await member.ban(reason=reason)
    await ctx.send(f"🔨 {member.mention} foi banido! Motivo: {reason or 'não especificado'}")

# ========== ERROS ==========
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("🚫 Você não tem permissão para usar este comando.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("⚠️ Faltando argumento no comando.")
    elif isinstance(error, commands.CommandNotFound):
        return  # ignora comandos inválidos
    else:
        await ctx.send(f"❌ Ocorreu um erro: {error}")

# ========== INICIAR ==========
if __name__ == "__main__":
    bot.run(TOKEN)

