# Notifier Agents

This document describes the agents (components) that make up the football match notifier system. Each agent has a specific responsibility, following a modular, dependency-injected architecture for maintainability and testability.

## Overview

The notifier system is composed of specialized agents that consume football match data from a RabbitMQ message queue and send push notifications via Pushbullet. The system uses a consumer pattern to process messages asynchronously.

## Agents

### 1. NotifierOrchestrator

**File**: `src/notifier.py`

**Role**: Central coordinator that orchestrates the notification workflow.

**Responsibilities**:

- Initializes dependent agents via dependency injection
- Sets up message handling for incoming match data
- Manages the consumer lifecycle
- Handles message processing and error propagation

**Key Methods**:

- `__init__()`: Injects dependencies
- `handle_match_message()`: Processes individual match messages
- `run()`: Starts the consumer and begins listening

### 2. RabbitMQConsumer

**File**: `src/messaging/rabbitmq_consumer.py`

**Role**: Handles all RabbitMQ message consumption operations.

**Responsibilities**:

- Establishes connection to RabbitMQ
- Declares message queues
- Consumes messages asynchronously
- Acknowledges processed messages
- Handles connection management and errors

**Key Methods**:

- `connect()`: Establishes RabbitMQ connection
- `start_consuming()`: Begins message consumption loop
- `close()`: Closes connection

### 3. PushbulletSender

**File**: `src/notifications/pushbullet_sender.py`

**Role**: Responsible for sending push notifications via Pushbullet.

**Responsibilities**:

- Initializes Pushbullet API client
- Formats and sends notification messages
- Handles API authentication and errors
- Validates API key configuration

**Key Methods**:

- `send_notification()`: Sends a formatted push notification

## Data Flow

```
RabbitMQ Queue
      ↓
RabbitMQConsumer.start_consuming()
      ↓
NotifierOrchestrator.handle_match_message()
      ↓
PushbulletSender.send_notification()
```

## Shared Components

- **Match Dataclass**: Defined in `shared/match.py`, provides deserialization from JSON messages
- **Configuration**: Centralized in `src/config.py` for RabbitMQ and Pushbullet settings
- **Logging**: Configured across all agents for observability

## Error Handling

Each agent implements appropriate error handling:

- Connection failures in RabbitMQConsumer
- API errors in PushbulletSender
- Message parsing errors in NotifierOrchestrator

The orchestrator ensures errors are logged without crashing the consumer.

## Message Processing

- Messages are consumed one by one from the queue
- Each message is deserialized into a Match object
- Notifications are formatted with match details (teams, score, date, championship)
- Successful processing acknowledges the message
- Failed messages are logged but acknowledged to prevent infinite retries

## Testing

Each agent can be tested independently due to dependency injection, allowing for:

- Mocked RabbitMQ connections for RabbitMQConsumer
- Mocked Pushbullet API for PushbulletSender
- Unit tests for message handling logic in NotifierOrchestrator
