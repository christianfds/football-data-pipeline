# Football Match Scraper and Notifier

A modular system that scrapes football match data from UOL and sends notifications via Pushbullet.

## Architecture

- **Scraper**: Scheduled job that fetches match data every 10 minutes and publishes to RabbitMQ
- **Notifier**: Consumer that processes match messages and sends Pushbullet notifications
- **RabbitMQ**: Message broker for decoupling scraper and notifier

## Setup

1. Clone the repository
2. Copy the environment file:

   ```bash
   cp .env.example .env
   ```

3. Edit `.env` with your actual values:
   - Get your Pushbullet API key from <https://www.pushbullet.com/#settings/account>
   - Update other settings as needed

4. Run the system:

   ```bash
   docker-compose up --build
   ```

## Environment Variables

- `PUSHBULLET_API_KEY`: Your Pushbullet API key for notifications
- `RABBITMQ_USER`: RabbitMQ username (default: user)
- `RABBITMQ_PASS`: RabbitMQ password (default: password)
- `RABBITMQ_HOST`: RabbitMQ host (default: rabbitmq)
- `QUEUE_NAME`: Queue name for messages (default: scrape_queue)

## Security

The `.env` file contains sensitive information and is ignored by Git. Never commit it to the repository.
