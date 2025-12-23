import pika
import os
import json
from pushbullet import Pushbullet
from shared.match import Match

def main():
    # Pushbullet setup
    api_key = os.getenv('PUSHBULLET_API_KEY')
    if not api_key:
        print("PUSHBULLET_API_KEY not set")
        return
    pb = Pushbullet(api_key)

    # Connect to RabbitMQ
    credentials = pika.PlainCredentials('user', 'password')
    connection = pika.BlockingConnection(pika.ConnectionParameters(host='rabbitmq', credentials=credentials))
    channel = connection.channel()

    # Declare queue
    channel.queue_declare(queue='scrape_queue')

    def callback(ch, method, properties, body):
        message = body.decode('utf-8')
        data = json.loads(message)
        match = Match.from_dict(data)
        print(f"Received match: {match}")

        # Format notification message
        notification_text = f"Match: {match.home_team} vs {match.away_team} on {match.date} at {match.time}\nScore: {match.score_home}-{match.score_away}\nChampionship: {match.championship}"

        # Send Pushbullet notification
        push = pb.push_note("Football Match Update", notification_text)
        print("Notification sent")

        # Acknowledge message
        ch.basic_ack(delivery_tag=method.delivery_tag)

    # Start consuming
    channel.basic_consume(queue='scrape_queue', on_message_callback=callback)
    print("Waiting for messages...")
    channel.start_consuming()

if __name__ == "__main__":
    main()