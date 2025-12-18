from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import unicodedata

TOKEN = "8265413934:AAFZ4DFNYyz5HNkXSt4yURksV1OwCs-LfuA"

# LINKS OFICIALES ATM
LINK_DEUDAS = "https://consultas.atm.gob.ec/PortalWEB/paginas/clientes/clp_criterio_consulta.jsp"
LINK_PAGOS = "https://consultas.atm.gob.ec/PagosAtm/faces/index.xhtml"
LINK_TRAMITES = "https://www.atm.gob.ec/tramites.php?cod_empresa=1"
LINK_LOGIN = "https://www.atm.gob.ec/detalle_servicios.php?cod_empresa=1&cod_servicios=5"

# ─────────────────────────────
# UTILIDADES IA
# ─────────────────────────────
def limpiar_texto(texto):
    texto = texto.lower()
    texto = ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )
    return texto

def menu_inline():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🧾 Consultar deudas", url=LINK_DEUDAS)],
        [InlineKeyboardButton("💳 Realizar pagos", url=LINK_PAGOS)],
        [InlineKeyboardButton("📄 Ver trámites", url=LINK_TRAMITES)],
        [InlineKeyboardButton("🔐 Iniciar sesión", url=LINK_LOGIN)]
    ])

# ─────────────────────────────
# COMANDOS
# ─────────────────────────────
def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "🤖 Hola, soy el Asistente Inteligente de la ATM.\n\n"
        "Puedes escribirme lo que necesitas, por ejemplo:\n"
        "• necesito hacer un pago\n"
        "• tengo multas\n"
        "• quiero hacer un trámite\n"
        "• no puedo iniciar sesión\n\n"
        "O selecciona una opción:",
        reply_markup=menu_inline()
    )

# ─────────────────────────────
# IA CONVERSACIONAL
# ─────────────────────────────
def chatbot(update: Update, context: CallbackContext):
    texto = limpiar_texto(update.message.text)

    pagos = ["pago", "pagar", "pagos", "cancelar", "matricula", "licencia"]
    deudas = ["deuda", "deudas", "multas", "infraccion", "debo", "pendiente"]
    tramites = ["tramite", "tramites", "requisitos", "documentos", "proceso"]
    login = ["login", "sesion", "ingresar", "entrar", "usuario", "contrasena"]

    if any(p in texto for p in pagos):
        update.message.reply_text(
            "💳 Entiendo que deseas **realizar un pago**.\n\n"
            "Puedes hacerlo en el portal oficial de la ATM 👇",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Ir a Pagos ATM", url=LINK_PAGOS)]
            ])
        )

    elif any(d in texto for d in deudas):
        update.message.reply_text(
            "🧾 Veo que quieres **consultar deudas o multas**.\n\n"
            "Accede aquí para verificar tus valores pendientes 👇",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Consultar deudas ATM", url=LINK_DEUDAS)]
            ])
        )

    elif any(t in texto for t in tramites):
        update.message.reply_text(
            "📄 Entiendo que buscas información sobre **trámites ATM**.\n\n"
            "Aquí puedes revisar todos los trámites disponibles 👇",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Ver trámites ATM", url=LINK_TRAMITES)]
            ])
        )

    elif any(l in texto for l in login):
        update.message.reply_text(
            "🔐 Parece que tienes problemas para **iniciar sesión**.\n\n"
            "Puedes acceder desde el portal oficial aquí 👇",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Iniciar sesión ATM", url=LINK_LOGIN)]
            ])
        )

    elif "hola" in texto or "buenas" in texto:
        update.message.reply_text(
            "👋 ¡Hola! Dime en qué puedo ayudarte.\n"
            "Puedo orientarte sobre pagos, deudas, trámites o acceso a la ATM."
        )

    else:
        update.message.reply_text(
            "❌ Solo puedo ayudarte con consultas relacionadas con la ATM.\n\n"
            "Intenta escribir algo como:\n"
            "• necesito hacer un pago\n"
            "• tengo multas\n"
            "• quiero un trámite\n",
            reply_markup=menu_inline()
        )

# ─────────────────────────────
# MAIN
# ─────────────────────────────
def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, chatbot))

    updater.start_polling()
    print("🤖 Bot ATM con IA conversacional activo")
    updater.idle()

if __name__ == "__main__":
    main()

