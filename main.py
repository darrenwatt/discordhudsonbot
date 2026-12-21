import json
import logging
import os
import random
import re
import time
from pathlib import Path

import discord
from discord import app_commands
from dotenv import load_dotenv
from prometheus_client import start_http_server, Counter, Histogram

# logging to stdout
logging.basicConfig(level=logging.INFO)
load_dotenv()

# token stuff
token = os.getenv('TOKEN')
if token is None:
    logging.critical("No TOKEN found in env")
    exit(1)

# character config: CHARACTER=hudson loads characters/hudson.json
character_name = os.getenv('CHARACTER', 'hudson').lower()
character_file = Path(__file__).parent / 'characters' / f'{character_name}.json'
try:
    character = json.loads(character_file.read_text(encoding='utf-8'))
except (OSError, json.JSONDecodeError) as e:
    logging.critical(f"Could not load character '{character_name}' from {character_file}: {e}")
    exit(1)

prefix = character['command_prefix']
abouttext = character['about']
privacy_policy_url = character['privacy_policy_url']
triggers = character['triggers']
# "words" match anywhere in a message (so "alien" also catches "aliens");
# "whole_words" only match as a separate word (so "ai" won't fire on "said")
for trigger in triggers:
    trigger['patterns'] = [re.compile(rf'\b{re.escape(w)}\b', re.IGNORECASE) for w in trigger.get('whole_words', [])]
logging.info(f"Loaded character {character['name']} with {sum(len(t['quotes']) for t in triggers)} quotes")

# Prometheus metrics
metrics_prefix = character['metrics_prefix']
MESSAGES_SENT = Counter(f'{metrics_prefix}_messages_sent_total', 'Total messages sent by the bot', ['trigger'])
RESPONSE_TIME = Histogram(f'{metrics_prefix}_response_time_seconds', 'Response time in seconds to process and answer a trigger', ['trigger'])

# Start Prometheus metrics server
metrics_port = int(os.getenv('METRICS_PORT', os.getenv('PORT', '8000')))
try:
    start_http_server(metrics_port)
    logging.info(f"Started Prometheus metrics server on port {metrics_port}")
except Exception as e:
    logging.error(f"Failed to start Prometheus metrics server: {e}")


class CharacterBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()


client = CharacterBot()


async def respond(send, text, trigger):
    start_time = time.perf_counter()
    logging.info(text)
    await send(text)
    MESSAGES_SENT.labels(trigger=trigger).inc()
    RESPONSE_TIME.labels(trigger=trigger).observe(time.perf_counter() - start_time)


@client.event
async def on_ready():
    logging.info('We have logged in as {0.user}'.format(client))


@client.tree.command(name=f"{prefix}-privacy", description="Show the privacy policy for this bot.")
async def privacy(interaction: discord.Interaction):
    await respond(interaction.response.send_message, f"My privacy policy is here: {privacy_policy_url}", 'slash_privacy')


@client.tree.command(name=f"{prefix}-help", description="Show information about this bot.")
async def help_command(interaction: discord.Interaction):
    await respond(interaction.response.send_message, abouttext, 'slash_help')


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if client.user.mentioned_in(message):
        if "@everyone" in message.content or "@here" in message.content:
            logging.info("This was a call to everyone or here which I'll quietly ignore ...")
        else:
            await respond(message.channel.send, abouttext, 'mention')

    content = message.content.lower()
    for trigger in triggers:
        if any(word in content for word in trigger.get('words', [])) or \
                any(p.search(message.content) for p in trigger['patterns']):
            await respond(message.channel.send, random.choice(trigger['quotes']), trigger['label'])


client.run(token)
