# Privacy Policy for Hudson Bot and Bishop Bot

**Last Updated:** December 21, 2026

This Privacy Policy explains how the following Discord applications (together, "the bots") handle, process, and protect your information:

| Bot | Character | Discord Application ID |
|-----|-----------|------------------------|
| **Hudson** | Private First Class William L. Hudson, from *Aliens* | `462282642801295360` |
| **Bishop** | Bishop, the Sulaco's synthetic executive officer, from *Aliens* | `1584672614280859648` |

Both bots run on the same code and handle data in the same way, so this policy applies equally to each. We value your privacy and are committed to keeping your interaction with the bots secure and private.

---

## 1. Data Processing and Collection

### Message Content
* **What we process:** Each bot processes the content of messages sent in Discord channels where it has access.
* **Why we process it:** This processing is done solely in-memory to detect specific keywords that trigger automated quote responses, and to notice when the bot is mentioned:
  * **Hudson:** `"alien"` (which also matches `"aliens"`) and `"hicks"`.
  * **Bishop:** `"android"`, `"synthetic"`, `"artificial person"`, `"bishop"` and `"AI"` (as a separate word only).
* **Storage and Retention:** **No message content is ever written to disk, stored in databases, or logged.** All message contents are immediately discarded after the keyword check is completed.

### Logging
* The bots log their own internal events (such as successfully connecting to the Discord gateway and the quotes they send).
* These logs are printed directly to standard output for bot health monitoring and do not include user message history, user IDs, or any personal data.

### Usage Metrics
* The bots keep anonymous, aggregate counters (how many responses were sent for each trigger, and how long they took) for health monitoring.
* These metrics contain no message content, user IDs, server IDs, or any other personal data.

---

## 2. Data Storage & Sharing
* **No Database Storage:** The bots do not maintain any database or persistent storage system.
* **No Third-Party Sharing:** We do not sell, trade, or share any user or message data with third parties.

---

## 3. Contact & Inquiries
If you have any questions or concerns regarding this Privacy Policy or the bots' data usage, please contact us via [Hudson on Top.gg](https://top.gg/discord/bots/462282642801295360) or by opening an issue on the [project repository](https://github.com/darrenwatt/discordhudsonbot).
