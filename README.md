# Search Dashboard

## Prerequisites

- Python 3.12.4

## Installation

|#|          Python              |         Commands            |          Notes              |
|-|-------------------------------|-----------------------------|-----------------------------|
|1|Clone the Project||First time only|
|2|Create a virtual environment|`python -m venv venv`|First time only|
|3|Activate the virtual environment| On macOS/Linux `source venv/bin/activate`||
|4|Install dependencies|`pip install -r requirements.txt`||
|5|Add db cred. at .env from .env.example file|`cp .env.example .env` --> then fill it with data|First time only|
|6|Migrate database schema|`python manage.py migrate`||
|7|run the server|`python manage.py runserver`||
