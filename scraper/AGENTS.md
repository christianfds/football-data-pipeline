# Scraper Agents

This document describes the agents (components) that make up the football match scraper system. Each agent has a specific responsibility, following a modular, dependency-injected architecture for maintainability and testability.

## Overview

The scraper system is composed of several specialized agents that work together to fetch, parse, transform, and publish football match data from UOL's website to a RabbitMQ message queue. The system uses a orchestrator pattern to coordinate these agents.

## Agents

### 1. ScraperOrchestrator

**File**: `src/scraper.py`

**Role**: Central coordinator that orchestrates the entire scraping workflow.

**Responsibilities**:

- Initializes all dependent agents via dependency injection
- Coordinates the execution flow: connect → fetch → parse → transform → publish → close
- Handles logging and error propagation
- Ensures proper resource cleanup

**Key Methods**:

- `__init__()`: Injects dependencies
- `run()`: Executes the complete scraping pipeline

### 2. RabbitMQClient

**File**: `src/messaging/rabbitmq_client.py`

**Role**: Handles all RabbitMQ messaging operations.

**Responsibilities**:

- Establishes connection to RabbitMQ with retry logic
- Declares message queues
- Publishes match data in batches as JSON messages
- Manages connection lifecycle (connect/close)
- Handles connection failures gracefully

**Key Methods**:

- `connect()`: Establishes RabbitMQ connection with retries
- `publish_message()`: Serializes and publishes match data
- `close()`: Closes connection

### 3. DataFetcher

**File**: `src/data/data_fetcher.py`

**Role**: Responsible for retrieving raw HTML data from the target website.

**Responsibilities**:

- Makes HTTP requests to UOL's football central page
- Handles request headers for proper scraping
- Validates response status
- Returns raw HTML content for parsing

**Key Methods**:

- `fetch_html()`: Performs the HTTP GET request and returns HTML

### 4. DataParser

**File**: `src/data/data_parser.py`

**Role**: Extracts structured data from raw HTML using web scraping techniques.

**Responsibilities**:

- Parses HTML using BeautifulSoup
- Locates the dynamic Vue.js state script tag
- Extracts JSON data containing matches and teams
- Handles parsing errors and missing data
- Returns structured teams and matches data

**Key Methods**:

- `parse_matches()`: Main parsing logic that extracts teams and matches from HTML

### 5. DataTransformer

**File**: `src/data/data_transformer.py`

**Role**: Transforms raw parsed data into standardized Match objects.

**Responsibilities**:

- Filters matches by date range (recent matches)
- Maps team and championship names to standardized formats
- Generates consistent UUIDs for match identification
- Creates Match dataclass instances with proper typing
- Applies business logic for data normalization

**Key Methods**:

- `transform_matches()`: Converts raw data to filtered Match objects
- `_generate_match_id()`: Creates deterministic UUIDs for matches

## Data Flow

```
Orchestrator
    ↓
RabbitMQClient.connect()
    ↓
DataFetcher.fetch_html()
    ↓
DataParser.parse_matches()
    ↓
DataTransformer.transform_matches()
    ↓
RabbitMQClient.publish_message()
    ↓
RabbitMQClient.close()
```

## Shared Components

- **Match Dataclass**: Defined in `shared/match.py`, provides serialization methods and consistent data structure
- **Configuration**: Centralized in `src/config.py` for constants and settings
- **Logging**: Configured across all agents for observability

## Error Handling

Each agent implements appropriate error handling:

- Network failures in DataFetcher
- Parsing failures in DataParser
- Connection issues in RabbitMQClient
- Data validation in DataTransformer

The orchestrator ensures errors are logged and resources are cleaned up properly.

## Scheduling

The scraper runs on a schedule using the `schedule` library:

- Executes immediately on startup
- Repeats every 10 minutes thereafter
- Runs indefinitely, checking for pending jobs every second

This ensures continuous monitoring of football match data without manual intervention.
