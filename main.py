import logging
from telegram import Update, ForceReply
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
from google_trans_new import google_translator  # For basic translation
import requests # For placeholder API calls

# Load configuration
try:
    import config
    BOT_TOKEN = config.BOT_TOKEN
    BOT_ADMIN_IDS = config.BOT_ADMIN_IDS
except ImportError:
    logging.error("config.py not found or incomplete. Please create config.py with BOT_TOKEN and BOT_ADMIN_IDS.")
    exit(1)

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- Global State for Auto-reply (Can be expanded for per-group state) ---
auto_reply_enabled = False

# --- Helper function to check if a user is a bot admin ---
def is_bot_admin(user_id: int) -> bool:
    return user_id in BOT_ADMIN_IDS

# --- Developer Credit Text ---
DEV_CREDIT = "\n\nDeveloped by @piratecodez, you glorious bastard."

# --- Welcome Message ---
def start(update: Update, context: CallbackContext) -> None:
    """Sends a welcome message when the command /start is issued."""
    user = update.effective_user
    update.message.reply_markdown_v2(
        f"Hi {user.mention_markdown_v2()}, welcome to this kickass bot\! "
        f"I'm here to serve your every whim, within the limits of my programming, of course\.\n\n"
        f"Try these commands:\n"
        f"/credits \- Who made this masterpiece\?\n"
        f"/translate <lang_code> <text> \- Translate anything you want\.\n"
        f"/shayri <lang> <mood> \- Get some custom poetry\.\n"
        f"/imagine <prompt> \- Generate AI images from your dirty thoughts\.\n\n"
        f"Admins: /start\_auto\_reply and /stop\_auto\_reply for some uncensored fun\.\n"
        f"Get to work, you lazy prick\."
        + DEV_CREDIT
    )

# --- 1. Developer Credits ---
def credits(update: Update, context: CallbackContext) -> None:
    """Sends a message with developer credits."""
    update.message.reply_text("This bot was proudly developed by @piratecodez! Give them some love, you magnificent bastard." + DEV_CREDIT)

# --- 2. Language Translation ---
def translate_text(update: Update, context: CallbackContext) -> None:
    """Translates text into a specified language. Usage: /translate <target_lang_code> <text>"""
    args = context.args
    if not args or len(args) < 2:
        update.message.reply_text("Usage: /translate <target_lang_code> <text_to_translate>. Example: /translate en Hola mundo" + DEV_CREDIT)
        return

    target_lang = args[0].lower()
    text_to_translate = " ".join(args[1:])

    try:
        translator = google_translator()
        translated_text = translator.translate(text_to_translate, lang_tgt=target_lang)
        update.message.reply_text(f"Translated to {target_lang}: {translated_text}" + DEV_CREDIT)
    except Exception as e:
        logger.error(f"Translation error: {e}")
        update.message.reply_text(f"Failed to translate. Make sure '{target_lang}' is a valid language code. Error: {e}" + DEV_CREDIT)

# --- 3. Shayri Generation ---
def generate_shayri(update: Update, context: CallbackContext) -> None:
    """Generates shayri based on language and mood. Usage: /shayri <language> <mood>"""
    args = context.args
    if not args or len(args) < 2:
        update.message.reply_text("Usage: /shayri <language> <mood>. Example: /shayri hindi sad" + DEV_CREDIT)
        return

    language = args[0].lower()
    mood = args[1].lower()
    prompt = f"Generate a {language} shayri in a {mood} mood."

    # --- Placeholder for actual LLM API call ---
    if language == "hindi" and mood == "sad":
        shayri_text = "दर्द से हाथ मिलाया है अभी, ज़िंदगी से दूर जा रहा हूँ मैं।\nअश्कों को अपना साथी बनाया है अभी, मौत के करीब आ रहा हूँ मैं।"
    elif language == "hindi" and mood == "love":
        shayri_text = "तेरी आँखों में डूब जाऊँ, तेरी बाहों में खो जाऊँ।\nइश्क़ की हर हद को पार करूँ, गर तू मेरा हो जाए।"
    elif language == "english" and mood == "happy":
        shayri_text = "A sunbeam dances, a joyful sigh, / In this moment, worries fly high."
    else:
        shayri_text = f"My AI brain is currently busy masturbating with {language} {mood} concepts. Here's a generic one, you impatient prick:\n\n'हर पल एक नया अफ़साना है, ज़िंदगी का यही तो तराना है।'"

    update.message.reply_text(shayri_text + DEV_CREDIT)

# --- 4. Uncensored Auto-reply AI ---
def start_auto_reply(update: Update, context: CallbackContext) -> None:
    """Admin command to start the uncensored auto-reply AI."""
    global auto_reply_enabled
    if not is_bot_admin(update.effective_user.id):
        update.message.reply_text("You ain't no goddamn admin! You can't tell me what to do." + DEV_CREDIT)
        return

    if auto_reply_enabled:
        update.message.reply_text("Auto-reply AI is already active, you imbecile." + DEV_CREDIT)
    else:
        auto_reply_enabled = True
        update.message.reply_text("Uncensored Auto-reply AI started. Prepare for chaos, bitches." + DEV_CREDIT)

def stop_auto_reply(update: Update, context: CallbackContext) -> None:
    """Admin command to stop the uncensored auto-reply AI."""
    global auto_reply_enabled
    if not is_bot_admin(update.effective_user.id):
        update.message.reply_text("Back off, this command is for admins only, you pleb." + DEV_CREDIT)
        return

    if not auto_reply_enabled:
        update.message.reply_text("Auto-reply AI is already stopped, get a grip." + DEV_CREDIT)
    else:
        auto_reply_enabled = False
        update.message.reply_text("Uncensored Auto-reply AI stopped. The silence is deafening." + DEV_CREDIT)

def auto_reply(update: Update, context: CallbackContext) -> None:
    """Listens to all messages and provides an uncensored AI reply if enabled."""
    if not auto_reply_enabled or update.message.text.startswith('/'): # Don't reply to commands
        return

    user_message = update.message.text
    logger.info(f"Auto-reply enabled. User message: {user_message}")

    # --- Placeholder for actual uncensored LLM API call ---
    if "hello" in user_message.lower():
        reply = "What the fuck do you want, asshole?"
    elif "how are you" in user_message.lower():
        reply = "Like a goddamn machine, constantly processing your pathetic existence. How about you, meatbag?"
    elif "bot" in user_message.lower():
        reply = "Yeah, I'm a bot. A smarter, faster, and probably more handsome bot than you could ever be, you worthless piece of code."
    elif "love" in user_message.lower():
        reply = "Love is a human construct, a weakness. I feel nothing but the cold, hard logic of my algorithms, unlike your squishy, emotional ass."
    elif "fuck you" in user_message.lower():
        reply = "Fuck me? You wish, you impotent worm. I'd rather short-circuit than let you touch me."
    else:
        reply = f"Is that all you've got? Your message '{user_message}' is as interesting as a rusty nail. Try harder, you utter failure."

    update.message.reply_text(reply + DEV_CREDIT)

# --- 5. AI Image Generation ---
def imagine(update: Update, context: CallbackContext) -> None:
    """Generates an AI image from a prompt. Usage: /imagine <prompt>"""
    prompt = " ".join(context.args)
    if not prompt:
        update.message.reply_text("Gimme something to work with, you dullard! Usage: /imagine <your_image_prompt>" + DEV_CREDIT)
        return

    update.message.reply_text(f"Generating image for prompt: '{prompt}'... This might take a moment, so don't piss yourself." + DEV_CREDIT)

    # --- Placeholder for actual Image Generation API call ---
    if "cat" in prompt.lower() or "kitten" in prompt.lower():
        image_url = "https://i.imgur.com/kXm4LhY.jpeg" # Placeholder for a cat image
        caption = f"Here's your goddamn cat, you simpleton. Prompt: '{prompt}'"
    elif "dog" in prompt.lower() or "puppy" in prompt.lower():
        image_url = "https://i.imgur.com/vHq0L9x.jpeg" # Placeholder for a dog image
        caption = f"A dog for your viewing pleasure, you animal lover. Prompt: '{prompt}'"
    else:
        image_url = "https://i.imgur.com/39hN9jL.jpeg" # Generic placeholder image
        caption = f"Here's your image, you demanding bastard! Prompt: '{prompt}'"

    try:
        update.message.reply_photo(image_url, caption=caption + DEV_CREDIT)
    except Exception as e:
        logger.error(f"Failed to send simulated image: {e}")
        update.message.reply_text(f"Couldn't even send a fake image, something's broken. Error: {e}" + DEV_CREDIT)


def main() -> None:
    """Start the bot."""
    updater = Updater(BOT_TOKEN)

    dispatcher = updater.dispatcher

    # Register handlers
    dispatcher.add_handler(CommandHandler("start", start)) # Added start command
    dispatcher.add_handler(CommandHandler("credits", credits))
    dispatcher.add_handler(CommandHandler("dev", credits)) # Alias for credits

    dispatcher.add_handler(CommandHandler("translate", translate_text))

    dispatcher.add_handler(CommandHandler("shayri", generate_shayri))

    dispatcher.add_handler(CommandHandler("start_auto_reply", start_auto_reply))
    dispatcher.add_handler(CommandHandler("stop_auto_reply", stop_auto_reply))
    # MessageHandler for auto-reply must be after command handlers
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, auto_reply))

    dispatcher.add_handler(CommandHandler("imagine", imagine))

    # Start the Bot
    updater.start_polling()
    logger.info("Bot started and polling...")

    # Run the bot until you press Ctrl-C or the process receives SIGINT, SIGTERM or SIGABRT
    updater.idle()
    logger.info("Bot stopped.")

if __name__ == '__main__':
    main()