import streamlit as st
import discord
from discord.ext import commands
import asyncio
import threading
from bot import bot  # importa seu bot configurado
import os

# ========= CONFIGURAÇÕES =========
st.set_page_config(page_title="Painel do Bot", page_icon="💬", layout="centered")

st.title("💬 Painel de Mensagens do Bot Discord")

# Campos de entrada
title = st.text_input("📝 Título do Embed", "Mensagem do Servidor")
description = st.text_area("💭 Descrição do Embed", "Digite aqui o conteúdo da mensagem...")
color = st.color_picker("🎨 Cor do Embed", "#7289da")
image_url = st.text_input("🖼️ URL da Imagem (opcional)", "")
channel_id = st.text_input("📢 ID do canal do Discord para enviar")

# Botão para enviar
if st.button("🚀 Enviar Mensagem"):
    if not channel_id:
        st.error("Por favor, insira o ID do canal!")
    else:
        try:
            embed = discord.Embed(title=title, description=description, color=int(color[1:], 16))
            if image_url:
                embed.set_image(url=image_url)

            async def send_embed():
                await bot.wait_until_ready()
                channel = bot.get_channel(int(channel_id))
                await channel.send(embed=embed)

            asyncio.run(send_embed())
            st.success("✅ Mensagem enviada com sucesso!")

        except Exception as e:
            st.error(f"❌ Erro ao enviar: {e}")

# ========== MANTER O BOT RODANDO ==========
def run_bot():
    asyncio.run(bot.start(os.getenv("DISCORD_TOKEN")))

threading.Thread(target=run_bot, daemon=True).start()
