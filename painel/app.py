import streamlit as st
import threading
import discord
import asyncio
import os

TOKEN = os.getenv("DISCORD_TOKEN")

# Configura Streamlit
st.set_page_config(page_title="Painel do Bot", page_icon="💬", layout="centered")
st.title("💬 Painel de Mensagens do Bot Discord")

# Campos de entrada
title = st.text_input("📝 Título do Embed", "Mensagem do Servidor")
description = st.text_area("💭 Descrição do Embed", "Digite aqui...")
color = st.color_picker("🎨 Cor do Embed", "#7289da")
image_url = st.text_input("🖼️ URL da Imagem (opcional)", "")
channel_id = st.text_input("📢 ID do canal do Discord")

# ========== Inicializa o bot ========== #
intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")

# Função para enviar mensagem
async def send_embed():
    channel = bot.get_channel(int(channel_id))
    if channel:
        embed = discord.Embed(title=title, description=description, color=int(color[1:], 16))
        if image_url:
            embed.set_image(url=image_url)
        await channel.send(embed=embed)
        return True
    return False

# Roda o bot em thread paralela
def run_bot():
    asyncio.run(bot.start(TOKEN))

threading.Thread(target=run_bot, daemon=True).start()

# Botão de envio de mensagem
if st.button("🚀 Enviar Mensagem"):
    async def main():
        try:
            result = await send_embed()
            if result:
                st.success("✅ Mensagem enviada com sucesso!")
            else:
                st.error("❌ Canal não encontrado ou bot não está pronto!")
        except Exception as e:
            st.error(f"❌ Erro: {e}")

    asyncio.run(main())
