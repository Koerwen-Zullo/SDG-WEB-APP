from REBASE import createApp  # Import the factory function to create the app

app = createApp()  # Create an instance of the Flask app

if __name__ == '__main__':
    app.run(debug=True)  # Run in debug mode for development
