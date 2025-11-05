import streamlit as st
import requests

st.set_page_config(page_title="Painel do Bot", page_icon="💬", layout="centered")
st.title("💬 Painel de Mensagens do Bot Discord")

# Entradas
webhook_url = st.text_input("🔗 URL do Webhook do Canal")
title = st.text_input("📝 Título do Embed", "Mensagem do Servidor")
description = st.text_area("💭 Descrição do Embed", "Digite aqui...")
color = st.color_picker("🎨 Cor do Embed", "#7289da")
image_url = st.text_input("🖼️ URL da Imagem (opcional)", "")

if st.button("🚀 Enviar Mensagem"):
    if not webhook_url:
        st.error("❌ Insira a URL do Webhook do canal!")
    else:
        embed = {
            "title": title,
            "description": description,
            "color": int(color[1:], 16)
        }
        if image_url:
            embed["image"] = {"url": image_url}

        data = {"embeds": [embed]}

        try:
            response = requests.post(webhook_url, json=data)
            if response.status_code == 204:
                st.success("✅ Mensagem enviada com sucesso!")
            else:
                st.error(f"⚠️ Erro ao enviar: {response.status_code} - {response.text}")
        except Exception as e:
            st.error(f"❌ Ocorreu um erro: {e}")
