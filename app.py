import streamlit as st
import discord
from bot_main import bot
import asyncio

st.set_page_config(page_title="Painel do Bot", page_icon="💬", layout="centered")
st.title("💬 Painel de Mensagens do Bot Discord")

# Campos de entrada
title = st.text_input("📝 Título do Embed", "Mensagem do Servidor")
description = st.text_area("💭 Descrição do Embed", "Digite aqui...")
color = st.color_picker("🎨 Cor do Embed", "#7289da")
image_url = st.text_input("🖼️ URL da Imagem (opcional)", "")
channel_id = st.text_input("📢 ID do canal do Discord")

if st.button("🚀 Enviar Mensagem"):
    if not channel_id:
        st.error("Por favor, insira o ID do canal!")
    else:
        try:
            embed = discord.Embed(title=title, description=description, color=int(color[1:], 16))
            if image_url:
                embed.set_image(url=image_url)
            loop = bot.loop
            channel = bot.get_channel(int(channel_id))
            if channel:
                future = asyncio.run_coroutine_threadsafe(channel.send(embed=embed), loop)
                future.result()
                st.success("✅ Mensagem enviada com sucesso!")
            else:
                st.error("❌ Canal não encontrado ou bot não está pronto!")
        except Exception as e:
            st.error(f"❌ Erro ao enviar: {e}")
