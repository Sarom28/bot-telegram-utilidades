# 🤖 Bot do Telegram — Utilidades

Bot multifuncional para o Telegram com comandos de clima, cotações de moedas e lembretes automáticos.

## Comandos

| Comando | Descrição | Exemplo |
|---------|-----------|---------|
| `/start` | Boas-vindas e lista de comandos | `/start` |
| `/clima` | Clima atual de qualquer cidade | `/clima São Paulo` |
| `/moeda` | Cotação em BRL (USD, BTC, ETH, SOL) | `/moeda BTC` |
| `/lembrete` | Agenda um lembrete por tempo | `/lembrete 30 Tomar remédio` |
| `/ajuda` | Lista todos os comandos | `/ajuda` |

## Instalação

```bash
git clone https://github.com/Sarom28/bot-telegram-utilidades
cd bot-telegram-utilidades
pip install python-telegram-bot requests
```

## Configuração

1. Crie seu bot no Telegram falando com [@BotFather](https://t.me/BotFather) e pegue o token
2. (Opcional) Crie uma chave gratuita na [OpenWeatherMap](https://openweathermap.org) para o comando `/clima`
3. Configure as variáveis de ambiente:

```bash
export BOT_TOKEN="seu_token_aqui"
export OPENWEATHER_KEY="sua_chave_aqui"  # opcional
```

## Execução

```bash
python bot.py
```

## Tecnologias

- Python 3.10+
- python-telegram-bot v20+
- requests
- OpenWeatherMap API (gratuita)
- AwesomeAPI (cotações — gratuita, sem chave)

## Estrutura

```
bot-telegram/
├── bot.py
└── README.md
```

## Licença

MIT
