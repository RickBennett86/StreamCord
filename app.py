import streamlit as st
import discord
from bot import bot
import os
import threading
import asyncio

# ========= CONFIGURAÇÕES =========
st.set_page_config(page_title="Painel do Bot", page_icon="💬", layout="centered")
st.title("💬 Painel de Mensagens do Bot Discord")

# Pega o canal padrão da variável de ambiente
DEFAULT_CHANNEL_ID = os.getenv("DISCORD_CHANNEL_ID")

# Campos de entrada
title = st.text_input("📝 Título do Embed", "Mensagem do Servidor")
description = st.text_area("💭 Descrição do Embed", "Digite aqui o conteúdo da mensagem...")
color = st.color_picker("🎨 Cor do Embed", "#7289da")
image_url = st.text_input("🖼️ URL da Imagem (opcional)", "")

# Botão para enviar
if st.button("🚀 Enviar Mensagem"):
    if not DEFAULT_CHANNEL_ID:
        st.error("❌ Canal padrão não definido!")
    else:
        try:
            embed = discord.Embed(
                title=title,
                description=description,
                color=int(color[1:], 16)
            )
            if image_url:
                embed.set_image(url=image_url)

            # Usa run_coroutine_threadsafe para não travar o Streamlit
            loop = asyncio.get_event_loop()
            channel = bot.get_channel(int(DEFAULT_CHANNEL_ID))
            if channel:
                future = asyncio.run_coroutine_threadsafe(channel.send(embed=embed), loop)
                future.result()  # espera enviar a mensagem
                st.success("✅ Mensagem enviada com sucesso!")
            else:
                st.error("❌ Canal não encontrado ou bot não está pronto!")

        except Exception as e:
            st.error(f"❌ Erro ao enviar: {e}")

# ========== MANTER O BOT RODANDO ==========

def start_bot():
    # Cria um loop assíncrono exclusivo para o bot
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(bot.start(os.getenv("DISCORD_TOKEN")))

# Roda o bot em background
threading.Thread(target=start_bot, daemon=True).start()
