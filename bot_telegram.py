"""
bot.py
------
Bot do Telegram com comandos úteis:
  /start     — boas-vindas
  /clima     — clima atual de uma cidade
  /moeda     — cotação em BRL (USD, BTC, ETH, SOL)
  /lembrete  — agenda um lembrete por tempo

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONFIGURAÇÃO ANTES DE RODAR:

1. Fale com @BotFather no Telegram, crie um bot e copie o token
2. Cole o token em BOT_TOKEN abaixo

3. (Opcional) Para o comando /clima funcionar:
   - Crie uma conta grátis em https://openweathermap.org
   - Gere uma API Key e cole em OPENWEATHER_KEY

4. Instale as dependências:
   pip install python-telegram-bot requests

5. Rode:
   python bot.py
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

import logging
import asyncio
import requests
from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# CONFIGURAÇÕES — EDITE AQUI
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

BOT_TOKEN       = "COLE_SEU_TOKEN_AQUI"       # obtenha com @BotFather
OPENWEATHER_KEY = "COLE_SUA_API_KEY_AQUI"     # opcional — openweathermap.org (grátis)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

logging.basicConfig(
    format="%(asctime)s — %(name)s — %(levelname)s — %(message)s",
    level=logging.INFO,
)
log = logging.getLogger(__name__)

# ── Handlers ──────────────────────────────────────────────────────────────────

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    nome = update.effective_user.first_name
    await update.message.reply_text(
        f"Oi, {nome}! 👋\n\n"
        "Comandos disponíveis:\n"
        "/clima <cidade> — clima atual\n"
        "/moeda <USD|BTC|ETH|SOL> — cotação em BRL\n"
        "/lembrete <minutos> <mensagem> — agenda um lembrete\n"
        "/ajuda — lista de comandos"
    )


async def clima(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    if not ctx.args:
        await update.message.reply_text("Uso: /clima São Paulo")
        return

    if OPENWEATHER_KEY == "COLE_SUA_API_KEY_AQUI":
        await update.message.reply_text(
            "⚠️ Configure OPENWEATHER_KEY no topo do arquivo para usar este comando."
        )
        return

    cidade = " ".join(ctx.args)
    try:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={cidade}&appid={OPENWEATHER_KEY}&units=metric&lang=pt_br"
        )
        dados = requests.get(url, timeout=5).json()

        if dados.get("cod") != 200:
            await update.message.reply_text(f"Cidade '{cidade}' não encontrada.")
            return

        desc  = dados["weather"][0]["description"].capitalize()
        temp  = dados["main"]["temp"]
        sens  = dados["main"]["feels_like"]
        umid  = dados["main"]["humidity"]
        vento = dados["wind"]["speed"]

        await update.message.reply_text(
            f"🌤 *{cidade.title()}*\n\n"
            f"{desc}\n"
            f"🌡 Temperatura: {temp:.1f}°C (sensação {sens:.1f}°C)\n"
            f"💧 Umidade: {umid}%\n"
            f"💨 Vento: {vento} m/s",
            parse_mode="Markdown",
        )
    except Exception as e:
        log.error("Erro clima: %s", e)
        await update.message.reply_text("Erro ao buscar clima. Tente novamente.")


async def moeda(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    if not ctx.args:
        await update.message.reply_text("Uso: /moeda USD  ou  /moeda BTC")
        return

    simbolo = ctx.args[0].upper()
    pares = {"USD": "USD-BRL", "BTC": "BTC-BRL", "ETH": "ETH-BRL", "SOL": "SOL-BRL"}

    if simbolo not in pares:
        await update.message.reply_text(
            f"Moeda '{simbolo}' não suportada.\nOpções: {', '.join(pares)}"
        )
        return

    try:
        url   = f"https://economia.awesomeapi.com.br/last/{pares[simbolo]}"
        dados = requests.get(url, timeout=5).json()
        chave = pares[simbolo].replace("-", "")
        valor = float(dados[chave]["bid"])

        await update.message.reply_text(
            f"💱 *{simbolo} → BRL*\n\nR$ {valor:,.2f}",
            parse_mode="Markdown",
        )
    except Exception as e:
        log.error("Erro moeda: %s", e)
        await update.message.reply_text("Erro ao buscar cotação.")


async def lembrete(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    if len(ctx.args) < 2:
        await update.message.reply_text("Uso: /lembrete 30 Tomar remédio")
        return

    try:
        minutos  = int(ctx.args[0])
        mensagem = " ".join(ctx.args[1:])
    except ValueError:
        await update.message.reply_text("O primeiro argumento deve ser o número de minutos.")
        return

    horario = datetime.now() + timedelta(minutes=minutos)
    await update.message.reply_text(
        f"⏰ Lembrete agendado!\n\n"
        f"Em {minutos} minuto(s) ({horario.strftime('%H:%M')}) vou te avisar:\n"
        f"*{mensagem}*",
        parse_mode="Markdown",
    )
    await asyncio.sleep(minutos * 60)
    await update.message.reply_text(f"🔔 Lembrete: *{mensagem}*", parse_mode="Markdown")


async def ajuda(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "📋 *Comandos disponíveis*\n\n"
        "/start — boas-vindas\n"
        "/clima <cidade> — clima atual\n"
        "/moeda <USD|BTC|ETH|SOL> — cotação em BRL\n"
        "/lembrete <min> <msg> — agenda lembrete\n"
        "/ajuda — esta mensagem",
        parse_mode="Markdown",
    )


async def desconhecido(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Comando não reconhecido. Use /ajuda.")


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    if BOT_TOKEN == "COLE_SEU_TOKEN_AQUI":
        print("❌ Configure BOT_TOKEN no topo do arquivo antes de rodar.")
        return

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start",    start))
    app.add_handler(CommandHandler("clima",    clima))
    app.add_handler(CommandHandler("moeda",    moeda))
    app.add_handler(CommandHandler("lembrete", lembrete))
    app.add_handler(CommandHandler("ajuda",    ajuda))
    app.add_handler(MessageHandler(filters.COMMAND, desconhecido))

    log.info("Bot iniciado. Ctrl+C para parar.")
    app.run_polling()


if __name__ == "__main__":
    main()
