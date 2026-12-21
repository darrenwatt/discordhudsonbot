# discordhudsonbot
Hudson, and now Bishop, from Aliens

They say things from the film Aliens.

Add Hudson to your Discord Server here: https://top.gg/bot/462282642801295360

Or using this link
Hudson https://discord.com/oauth2/authorize?client_id=462282642801295360&permissions=3072&scope=bot+applications.commands
Bishop https://discord.com/oauth2/authorize?client_id=1584672614280859648&permissions=3072&scope=bot+applications.commands


## Running

One codebase runs any character. Each character is a JSON file in `characters/` (name, about text, slash-command prefix, trigger words and quotes), and each runs as its own Discord bot with its own token:

```
docker build -t aliensbot .
docker run -d -e TOKEN=<hudson token> -e CHARACTER=hudson aliensbot
docker run -d -e TOKEN=<bishop token> -e CHARACTER=bishop -e METRICS_PORT=8001 aliensbot
```
