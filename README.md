# discordhudsonbot
Hudson from Aliens

He says things from the film Aliens.

Add him to your Discord Server here: https://top.gg/bot/462282642801295360

Or using this link https://discord.com/oauth2/authorize?client_id=462282642801295360&permissions=3072&scope=bot

## Running

One codebase runs any character. Each character is a JSON file in `characters/` (name, about text, slash-command prefix, trigger words and quotes), and each runs as its own Discord bot with its own token:

```
docker build -t aliensbot .
docker run -d -e TOKEN=<hudson token> -e CHARACTER=hudson aliensbot
docker run -d -e TOKEN=<bishop token> -e CHARACTER=bishop -e METRICS_PORT=8001 aliensbot
```
