import streamlit as st
import discord
import asyncio
import os

TOKEN = os.getenv("DISCORD_TOKEN")

# ========== CONFIGURAÇÃO STREAMLIT =========
st.set_page_config(page_title="Painel do Bot", page_icon="💬", layout="centered")
st.title("💬 Painel de Mensagens do Bot Discord")

# Campos de entrada
title = st.text_input("📝 Título do Embed", "Mensagem do Servidor")
description = st.text_area("💭 Descrição do Embed", "Digite aqui...")
color = st.color_picker("🎨 Cor do Embed", "#7289da")
image_url = st.text_input("🖼️ URL da Imagem (opcional)", "")
channel_id = st.text_input("📢 ID do canal do Discord")

# Inicializa o cliente do Discord sem rodar bot.run()
intents = discord.Intents.default()
intents.message_content = True
bot_client = discord.Client(intents=intents)

async def send_embed():
    channel = bot_client.get_channel(int(channel_id))
    if channel:
        embed = discord.Embed(title=title, description=description, color=int(color[1:], 16))
        if image_url:
            embed.set_image(url=image_url)
        await channel.send(embed=embed)
        return True
    return False

if st.button("🚀 Enviar Mensagem"):
    if not channel_id:
        st.error("Por favor, insira o ID do canal!")
    else:
        async def main():
            await bot_client.login(TOKEN)
            await bot_client.connect()
            result = await send_embed()
            if result:
                st.success("✅ Mensagem enviada com sucesso!")
            else:
                st.error("❌ Canal não encontrado ou bot não está pronto!")

        try:
            asyncio.run(main())
        except Exception as e:
            st.error(f"❌ Erro: {e}")
