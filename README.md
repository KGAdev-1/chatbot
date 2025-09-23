# 🤖 Django Chatbot Application

A sophisticated, real-time chatbot application built with Django, featuring WebSocket communication, multi-language support, and an analytics dashboard. This chatbot is designed for customer support with intelligent responses in English, French, and Kinyarwanda.

## ✨ Features

- **Real-time Chat Interface**: WebSocket-based communication for instant messaging
- **Multi-language Support**: Responds in English, French, and Kinyarwanda
- **Intelligent Responses**: Powered by ChatterBot with custom training data
- **Analytics Dashboard**: Visual performance metrics with Plotly charts
- **Modern UI**: Responsive design with Tailwind CSS
- **Custom Filters**: Spam and advertisement content filtering
- **Performance Tracking**: Message count and response time analytics
- **Customer Support Focus**: Pre-trained for common customer service scenarios

## 🏗️ Project Structure

```
chatbot/
├── chatbot/                 # Django project settings
│   ├── settings.py         # Main configuration
│   ├── urls.py            # URL routing
│   ├── asgi.py            # ASGI configuration for WebSockets
│   └── wsgi.py            # WSGI configuration
├── chat/                   # Main chat application
│   ├── models.py          # Database models
│   ├── views.py           # View logic and dashboard
│   ├── consumers.py       # WebSocket consumer
│   ├── routing.py         # WebSocket routing
│   ├── filters.py         # Custom chatbot filters
│   ├── urls.py            # Chat app URLs
│   ├── templates/         # HTML templates
│   │   ├── chat.html      # Chat interface
│   │   └── dashboard.html # Analytics dashboard
│   ├── static/            # Static files (CSS, images)
│   └── management/        # Custom Django commands
│       └── commands/
│           └── train.py   # Chatbot training command
├── theme/                  # Tailwind CSS theme
│   ├── static_src/        # Source files for Tailwind
│   └── templates/         # Base templates
├── requirements.txt        # Python dependencies
├── manage.py              # Django management script
└── db.sqlite3             # SQLite database
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Node.js and npm (for Tailwind CSS)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/g1kdo/chatbot.git
cd chatbot
```

### 2. Create a Virtual Environment

#### Windows:
```bash
# Create virtual environment
python -m venv chatbot_env

# Activate virtual environment
chatbot_env\Scripts\activate
```

#### macOS/Linux:
```bash
# Create virtual environment
python3 -m venv chatbot_env

# Activate virtual environment
source chatbot_env/bin/activate
```

### 3. Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Install Node.js dependencies for Tailwind CSS
cd theme/static_src
npm install
cd ../..
```

### 4. Database Setup

```bash
# Run migrations
python manage.py migrate

# Create a superuser (optional)
python manage.py createsuperuser
```

### 5. Train the Chatbot

```bash
# Train the chatbot with custom data
python manage.py train
```

### 6. Build Tailwind CSS

```bash
# Build Tailwind CSS for production
cd theme/static_src
npm run build
cd ../..
```

### 7. Run the Development Server

```bash
# Start the Django development server
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 🎯 Usage

### Chat Interface
- Navigate to `http://127.0.0.1:8000/` to access the chat interface
- Type messages in the input field and press Enter or click "Katy"
- The chatbot will respond in real-time using WebSocket communication
- Click the "+" button to start a new conversation

### Analytics Dashboard
- Visit `http://127.0.0.1:8000/dashboard/` to view performance metrics
- View message frequency charts and response time analytics
- Data is automatically collected during chat sessions

### Admin Interface
- Access `http://127.0.0.1:8000/admin/` for Django admin
- Manage chatbot data and view chat statistics

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root for environment-specific settings:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Chatbot Configuration

The chatbot is configured in `chatbot/settings.py`:

```python
CHATTERBOT = {
    'name': 'Customer Support Bot',
    'logic_adapters': [
        'chatterbot.logic.BestMatch',
        'chatterbot.logic.MathematicalEvaluation',
        'chatterbot.logic.SpecificResponseAdapter',
        'chatterbot.logic.TimeLogicAdapter',
    ],
    'preprocessors': [
        'chatterbot.preprocessors.clean_whitespace',
        'chatterbot.preprocessors.convert_to_ascii',
        'chatterbot.preprocessors.to_lowercase',
        'chatterbot.preprocessors.remove_stopwords',
        'chatterbot.preprocessors.expand_contractions',
    ],
    'filters': [
        'chat.filters.CustomFilter',
        'chatterbot.filters.RepetitiveResponseFilter'
    ],
    'storage_adapter': 'chatterbot.storage.SQLStorageAdapter',
    'database': 'db.sqlite3',
}
```

## 🎨 Customization

### Adding New Training Data

Edit `chat/management/commands/train.py` to add new conversation patterns:

```python
trainer.train([
    "Your question", "Your response",
    # Add more Q&A pairs here
])
```

### Custom Filters

Modify `chat/filters.py` to add custom content filtering:

```python
class CustomFilter(BaseFilter):
    def apply(self, statement):
        unwanted_words = ['spam', 'advertisement']
        for word in unwanted_words:
            if word in statement.text.lower():
                return "Sorry, I cannot provide that information."
        return statement.text
```

### Styling

- Modify `chat/static/chat/style.css` for custom chat styling
- Update `theme/static_src/src/styles.css` for Tailwind CSS customization
- Run `npm run dev` in `theme/static_src/` for live CSS compilation

## 📊 Database Models

### ChatStat Model

Tracks chatbot performance metrics:

```python
class ChatStat(models.Model):
    message_count = models.IntegerField()
    avg_response_time = models.FloatField()
    created_at = models.DateTimeField()
```

## 🔌 API Endpoints

- `GET /` - Chat interface
- `GET /dashboard/` - Analytics dashboard
- `GET /admin/` - Django admin interface
- `WS /ws/chat/` - WebSocket endpoint for real-time chat

## 🛠️ Development

### Running Tests

```bash
python manage.py test
```

### Database Migrations

```bash
# Create new migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### Static Files

```bash
# Collect static files for production
python manage.py collectstatic
```

## 🚀 Deployment

### Production Settings

1. Set `DEBUG = False` in settings.py
2. Configure proper `ALLOWED_HOSTS`
3. Use a production database (PostgreSQL recommended)
4. Set up proper static file serving
5. Configure WebSocket support in your web server

### Environment Variables for Production

```env
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost/dbname
```

## 📝 Dependencies

### Core Dependencies
- **Django 5.1.3** - Web framework
- **channels 4.0.0** - WebSocket support
- **chatterbot 1.0.8** - Chatbot framework
- **daphne 4.0.0** - ASGI server

### Data & Visualization
- **pandas 2.1.4** - Data manipulation
- **plotly 5.17.0** - Interactive charts

### Utilities
- **langdetect 1.0.9** - Language detection
- **python-decouple 3.8** - Environment configuration
- **django-tailwind 3.8.0** - CSS framework

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

1. **WebSocket Connection Failed**
   - Ensure you're using `python manage.py runserver` (not just Django's default)
   - Check that channels and daphne are properly installed

2. **Tailwind CSS Not Loading**
   - Run `npm install` in `theme/static_src/`
   - Execute `npm run build` to compile CSS

3. **Chatbot Not Responding**
   - Run `python manage.py train` to train the chatbot
   - Check that the database is properly migrated

4. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Verify your virtual environment is activated

### Getting Help

- Check the Django documentation: https://docs.djangoproject.com/
- ChatterBot documentation: https://chatterbot.readthedocs.io/
- Channels documentation: https://channels.readthedocs.io/

## 🎉 Acknowledgments

- Django team for the excellent web framework
- ChatterBot contributors for the chatbot library
- Channels team for WebSocket support
- Tailwind CSS for the utility-first CSS framework

---

**Happy Chatting! 🤖💬**