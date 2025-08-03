from chatbot import Chatbot
from recommender import MovieRecommender

def main():
    print("Welcome to the Movie Recommendation Chatbot!")
    chatbot = Chatbot()
    recommender = MovieRecommender()

    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Chatbot: Goodbye!")
            break
        
        response = chatbot.get_response(user_input)
        print(f"Chatbot: {response}")

        if "recommend" in user_input.lower():
            preferences = input("Please tell me your movie preferences: ")
            recommended_movies = recommender.recommend_movies(preferences)
            print("Recommended Movies:", recommended_movies)

if __name__ == "__main__":
    main()