# Football Match Scraper and Notifier 🏆

An educational project demonstrating modern software architecture patterns through a real-world football match notification system.

## 🎓 Learning Objectives

This project serves as a comprehensive learning resource for:

- **Microservices Architecture**: Decoupled services communicating via message queues
- **Dependency Injection**: Clean architecture with testable, modular components
- **Message Queue Patterns**: Asynchronous communication with RabbitMQ
- **Containerization**: Docker and Docker Compose for service orchestration
- **Web Scraping**: HTML parsing and data extraction techniques
- **Scheduled Tasks**: Background job processing and scheduling
- **Environment Configuration**: Secure handling of sensitive data
- **Testing Strategies**: Unit testing with pytest and snapshot testing
- **Logging and Monitoring**: Structured logging across distributed services

## 🏗️ Architecture Overview

### System Components

```mermaid
graph LR
    A[Scraper Service] -->|Publishes Match Data| B[RabbitMQ Message Queue]
    B -->|Consumes Messages| C[Notifier Service]
    C -->|Checks Duplicates| D[Redis Cache]
    
    subgraph "Scraper Components"
        A1[Data Fetcher]
        A2[Parser]
        A3[Transformer]
        A4[Publisher]
    end
    
    subgraph "Notifier Components"
        C1[Consumer]
        C2[Deduplicator]
        C3[Pushbullet Sender]
    end
    
    A --- A1
    A --- A2
    A --- A3
    A --- A4
    
    C --- C1
    C --- C2
    C --- C3
    
    C3 -->|Push Notifications| E[Mobile Device]
    
    style A fill:#e1f5fe
    style B fill:#fff3e0
    style C fill:#f3e5f5
    style D fill:#ffebee
    style E fill:#e8f5e8
```

### Key Technologies

- **Python 3.9**: Core programming language
- **Docker & Docker Compose**: Containerization and orchestration
- **RabbitMQ**: Message broker for service communication
- **Redis**: In-memory cache for notification deduplication
- **BeautifulSoup**: HTML parsing and web scraping
- **Pika**: RabbitMQ client library
- **Pushbullet API**: Notification service
- **Pytest**: Testing framework
- **Schedule**: Job scheduling library

## 📚 Educational Concepts Demonstrated

### 1. **Modular Architecture & Dependency Injection**

```python
# Example from scraper/src/scraper.py
class ScraperOrchestrator:
    def __init__(self, rabbitmq_client, data_fetcher, data_parser, data_transformer):
        self.rabbitmq_client = rabbitmq_client
        self.data_fetcher = data_fetcher
        # ... dependency injection allows easy testing and flexibility
```

**Learning Points:**

- Separation of concerns
- Dependency injection patterns
- Interface design
- Testability through mocking

### 2. **Message Queue Communication**

```python
# Asynchronous producer-consumer pattern
scraper.publish_match(match)  # Producer
notifier.consume_and_notify()  # Consumer
```

**Learning Points:**

- Asynchronous programming
- Event-driven architecture
- Service decoupling
- Fault tolerance

### 3. **Web Scraping Techniques**

```python
# HTML parsing with BeautifulSoup
soup = BeautifulSoup(html_content, 'html.parser')
script_tag = soup.find('script', {'id': 'VUELAND_CORE_STATE'})
```

**Learning Points:**

- DOM manipulation
- Data extraction strategies
- Error handling for web requests
- Rate limiting and politeness

### 5. **Caching and Deduplication**

```python
# Redis-based deduplication
if deduplicator.is_duplicate("pushbullet", match.id):
    logger.info("Duplicate notification skipped")
    return
deduplicator.mark_as_sent("pushbullet", match.id)
```

**Learning Points:**

- Cache-based deduplication strategies
- TTL (Time To Live) management
- Unique identifier generation
- Cross-service state management

### 6. **Container Orchestration**

```yaml
# docker-compose.yml - Multi-service coordination
services:
  redis:
    image: redis:7-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
  scraper:
    depends_on:
      rabbitmq:
        condition: service_healthy
  notifier:
    depends_on:
      rabbitmq:
        condition: service_healthy
      redis:
        condition: service_healthy
```

**Learning Points:**

- Container networking
- Service dependencies
- Environment management
- Health checks

## 🚀 Quick Start for Learning

### Prerequisites

- Docker and Docker Compose
- Git
- Basic Python knowledge

### Setup Steps

1. **Clone and Setup Environment**

   ```bash
   git clone <repository-url>
   cd football-match-notifier
   cp .env.example .env
   ```

2. **Configure Environment**
   Edit `.env` with your settings:

   ```bash
   # Get your Pushbullet API key from https://www.pushbullet.com/#settings/account
   PUSHBULLET_API_KEY=your_api_key_here
   ```

3. **Launch the System**

   ```bash
   docker-compose up --build
   ```

4. **Observe the System**
   - Scraper fetches data every 10 minutes
   - Messages flow through RabbitMQ
   - Notifications are sent (or logged if API key is placeholder)

## 🎯 Learning Exercises

### Beginner Level

1. **Modify Notification Format**
   - Change how match notifications are displayed
   - Add new fields to the notification message

2. **Add Logging**
   - Enhance logging in different components
   - Add structured logging with context

3. **Environment Variables**
   - Add new configuration options
   - Understand environment-based configuration

### Intermediate Level

1. **Add New Data Source**
   - Implement scraping from another football website
   - Compare parsing strategies

2. **Implement Retry Logic**
   - Add retry mechanisms for failed operations
   - Handle transient failures gracefully

3. **Add Tests**
   - Write unit tests for new components
   - Practice test-driven development

### Advanced Level

1. **Add Database Persistence**
   - Store match data in a database
   - Implement data caching strategies

2. **Implement REST API**
   - Add HTTP endpoints for match data
   - Create a web interface

3. **Add Monitoring**
   - Implement health checks
   - Add metrics collection

## 🧪 Testing the System

### Run Tests

```bash
cd notifier/src
pytest tests/
```

### Manual Testing

```bash
# Check RabbitMQ management interface
open http://localhost:15672 (user: user, pass: password)

# Check Redis
docker exec -it <redis_container> redis-cli

# View container logs
docker-compose logs -f scraper
docker-compose logs -f notifier
```

## 📖 Code Structure

```
football-match-notifier/
├── docker-compose.yml          # Service orchestration
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
├── shared/                    # Shared data models
│   └── match.py              # Match dataclass
├── scraper/                   # Scraper service
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── AGENTS.md             # Component documentation
│   └── src/
│       ├── config.py         # Configuration
│       ├── scraper.py        # Main orchestrator
│       ├── messaging/        # RabbitMQ client
│       ├── data/             # Scraping components
│       └── tests/            # Test suite
├── notifier/                  # Notifier service
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── AGENTS.md             # Component documentation
│   └── src/
│       ├── config.py         # Configuration
│       ├── notifier.py       # Main orchestrator
│       ├── messaging/        # RabbitMQ consumer
│       ├── notifications/    # Pushbullet sender
│       ├── deduplication/    # Redis deduplicator
│       └── tests/            # Test suite
```

## 🔒 Security Considerations

- API keys are stored in environment variables
- `.env` file is gitignored to prevent credential leaks
- Use placeholder values for development
- Never commit sensitive data

## 🤝 Contributing

This project is designed for educational purposes. Feel free to:

- Submit issues for bugs or improvements
- Create pull requests with enhancements
- Suggest new learning exercises
- Share your learning experiences

## 📚 Further Reading

- [RabbitMQ Tutorials](https://www.rabbitmq.com/tutorials)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Dependency Injection Patterns](https://martinfowler.com/articles/injection.html)
- [Web Scraping Best Practices](https://blog.apify.com/web-scraping-best-practices/)

---

**Happy Learning!** 🎓 This project demonstrates how real-world systems are built using modern software engineering practices.
