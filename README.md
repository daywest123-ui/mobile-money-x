# Mobile Money X 🤖

Phone-first Telegram content-income assistant.

## MVP
- Telegram commands
- Daily content ideas
- Hooks, short scripts, captions and hashtags
- Manual performance tracking
- No Telegram token stored in source code

## Security
Store `TELEGRAM_BOT_TOKEN` only as a GitHub Actions secret. Never commit it to the repository.

## Architecture
Telegram → cloud bot → content package → social post → performance log → iteration

The first release deliberately avoids automatic social-account login/posting.
