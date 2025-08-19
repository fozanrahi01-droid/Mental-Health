# Mental Health Support Bot

A simple chatbot that analyzes mood from text and provides supportive responses and self-care recommendations.

## Features

- **Mood Analyzer**: Detects positive, neutral, or negative mood from text input
- **Companion**: Provides empathetic responses based on detected mood
- **Self-Care Recommender**: Suggests appropriate mental wellness activities

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/mental-health-bot.git
   cd mental-health-bot
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   python -m textblob.download_corpora
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and navigate to `http://localhost:5000`

## How It Works

1. The user enters how they're feeling in the text box
2. The Mood Analyzer determines the sentiment (positive, neutral, negative)
3. The Companion provides an appropriate supportive response
4. The Self-Care Recommender suggests activities based on the mood

## Technologies Used

- Python
- Flask (web framework)
- TextBlob (sentiment analysis)
- HTML/CSS/JavaScript (frontend)

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## License

MIT