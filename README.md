# 💬 StreamCord

**StreamCord** é um projeto que une **Discord.py** e **Streamlit**, criando um sistema completo de gerenciamento de servidor com painel visual.  
Com ele, você pode enviar mensagens personalizadas (embeds) para o Discord, além de executar comandos administrativos diretamente do bot.

---

## 🚀 Funcionalidades

### 🤖 Bot do Discord
- Comandos administrativos:
  - `!clear` — limpa mensagens do chat.
  - `!kick` — expulsa um membro.
  - `!ban` — bane um membro.
- Comandos utilitários:
  - `!ping` — verifica se o bot está ativo.
  - `!wiki <termo>` — retorna um resumo da Wikipédia.
  - `!testar_dm` — envia uma mensagem direta de teste.
- Sistema automático de **mensagens de inatividade** (verifica usuários ausentes há mais de 3 dias).
- Totalmente compatível com o **Render** e **UptimeRobot** para manter o bot online 24h.

### 🖥️ Painel Streamlit
- Interface amigável e intuitiva.
- Envio de mensagens via **Webhook** diretamente para o canal do Discord.
- Criação de **embeds personalizados**:
  - Título, descrição, imagem e cor customizável.
- Funciona em paralelo com o bot (ambos podem ser hospedados no Render).

---

## 🧩 Estrutura de Pastas

```
StreamCord/
├── bot/
│   ├── bot.py
│   ├── requirements.txt
│   └── render.yaml
├── painel/
│   ├── app.py
│   ├── requirements.txt
│   └── render.yaml
└── README.md
```

---

## ⚙️ Instalação e Execução Local

### 1. Clone o repositório
```bash
git clone https://github.com/RickBennett86/StreamCord.git
cd StreamCord
```

### 2. Configure o ambiente do bot
```bash
cd bot
pip install -r requirements.txt
set DISCORD_TOKEN=seu_token_aqui
python bot.py
```

### 3. Configure o painel
```bash
cd ../painel
pip install -r requirements.txt
set DISCORD_TOKEN=seu_token_aqui
streamlit run app.py
```

Depois, acesse o link do Streamlit (geralmente `http://localhost:8501`) para abrir o painel interativo.

---

## ☁️ Hospedagem no Render

O projeto já está configurado com os arquivos `render.yaml` prontos para deploy.  
Basta criar **dois serviços** no [Render](https://render.com):

1. **Bot (Python Web Service)**
   - Caminho: `./bot`
   - Usa `bot/requirements.txt` e `bot/render.yaml`
2. **Painel (Streamlit Web Service)**
   - Caminho: `./painel`
   - Usa `painel/requirements.txt` e `painel/render.yaml`

Não esqueça de configurar a variável de ambiente:
```
DISCORD_TOKEN = seu_token_do_bot
```

---

## 🕒 Mantendo o bot ativo

Como o Render Free pode hibernar após inatividade, use o [UptimeRobot](https://uptimerobot.com/) para fazer *ping* no link HTTPS do Render a cada 5 minutos.  
Isso manterá tanto o painel quanto o bot sempre online.

---

## 🧠 Tecnologias Utilizadas
- [Python 3.11+](https://www.python.org/)
- [discord.py](https://pypi.org/project/discord.py/)
- [Streamlit](https://streamlit.io/)
- [Flask](https://flask.palletsprojects.com/)
- [Wikipedia API](https://pypi.org/project/wikipedia/)
- [Render](https://render.com/)
- [UptimeRobot](https://uptimerobot.com/)

---

## 📜 Licença
Este projeto é de código aberto sob a licença MIT.  
Sinta-se livre para usar, modificar e compartilhar — dando os devidos créditos.  

---

### ✨ Autor
Desenvolvido por **Henrique dos Santos Teixeira** 💻  
> Um projeto divertido e funcional para integrar Discord e Streamlit de forma prática!
