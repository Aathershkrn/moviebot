# Movie Chatbot

This project is a movie recommendation chatbot that suggests movies based on user preferences and IMDb ratings. The chatbot interacts with users to gather their preferences and provides tailored movie suggestions.

## Features

- Interactive chatbot interface
- Movie recommendations based on user preferences
- Fetches IMDb ratings for suggested movies

## Project Structure

```
movie-chatbot
├── src
│   ├── main.py          # Entry point of the application
│   ├── chatbot          # Contains the chatbot logic
│   │   └── __init__.py
│   ├── recommender      # Contains the movie recommendation logic
│   │   └── __init__.py
│   └── utils            # Contains utility functions
│       └── __init__.py
├── requirements.txt     # Lists project dependencies
└── README.md            # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd movie-chatbot
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   python src/main.py
   ```

## Usage

Once the application is running, you can interact with the chatbot by typing your movie preferences. The chatbot will respond with movie suggestions and their IMDb ratings.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License.