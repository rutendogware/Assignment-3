#ASSIGNMENT 3


QUESTION 1
def classify_number():
    while True:
        user_input = input("Enter an integer: ")
        try:
            number = int(user_input)
            break  # Exit loop once a valid integer is entered
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


QUESTION 2
def classify_number():
    while True:
        user_input = input("Enter an integer (or type 'exit' to quit): ")
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        try:
            number = int(user_input)
            if number > 0:
                print("Positive")
            elif number < 0:
                print("Negative")
            else:
                print("Zero")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")



QUESTION 3
def get_valid_number():
    while True:
        user_input = input("Enter a number: ")
        try:
            number = float(user_input)  # Use int(user_input) if you want only integers
            print(f"You entered: {number}")
            break
        except ValueError:
            print("Error: That's not a valid number. Please try again.")

# Run the function
get_valid_number()


QUESTION 4
# List of names to write
names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]

# Write names to the file
with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")  # Write each name on a new line

# Read names from the file and print
with open("names.txt", "r") as file:
    print("Names in the file:")
    for line in file:
        print(line.strip())  # strip() removes the newline character

QUESTION 5
# Sample list of temperatures in Celsius
celsius_temps = [0, 20, 37, 100, -10]

# Use map and a lambda function to convert each temperature
fahrenheit_temps = list(map(lambda c: c * 9/5 + 32, celsius_temps))

# Print the converted list
print("Celsius temperatures:", celsius_temps)
print("Fahrenheit temperatures:", fahrenheit_temps)

QUESTION 6
def divide_numbers(numerator, denominator):
    try:
        result = numerator / denominator
        return result
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except TypeError:
        print("Error: Both numerator and denominator must be numbers.")



QUESTION 7
# Define the custom exception
class NegativeNumberError(Exception):
    pass

# Function that raises NegativeNumberError if the number is negative
def check_positive(number):
    if number < 0:
        raise NegativeNumberError(f"Negative number detected: {number}")

# Demonstrate usage
try:
    check_positive(-5)
except NegativeNumberError as e:
    print(f"Caught an exception: {e}")


QUESTION 8
import random

def generate_random_numbers(count, start, end):
    return [random.randint(start, end) for _ in range(count)]

def calculate_average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

# Generate 10 random integers between 1 and 100
random_numbers = generate_random_numbers(10, 1, 100)

# Calculate the average
average = calculate_average(random_numbers)

# Print results
print("Random numbers:", random_numbers)
print(f"Average: {average:.2f}")



QUESTION 9

import re


def extract_emails(text):
    """
    Extracts all email addresses from a given text using a regular expression.

    Args:
        text (str): The input text to search for email addresses.

    Returns:
        list: A list of valid email addresses found in the text. Returns empty list if none found.
    """
    # Regex pattern for email: matches most common email formats
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(email_pattern, text)


def validate_date(date_str):
    """
    Validates a date string in the format 'YYYY-MM-DD' using a regular expression.

    Args:
        date_str (str): The date string to validate.

    Returns:
        bool: True if the date is valid, False otherwise.
    """
    # Regex pattern for YYYY-MM-DD
    date_pattern = r'^\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])$'
    if not re.match(date_pattern, date_str):
        return False

    # Additional validation for date logic (e.g., Feb 29 only in leap years)
    try:
        year, month, day = map(int, date_str.split('-'))
        if month == 2 and day == 29:
            # Check for leap year
            if not (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
                return False
        elif month in [4, 6, 9, 11] and day > 30:
            return False
        return True
    except ValueError:
        return False


def replace_word(text, old_word, new_word):
    """
    Replaces all occurrences of a word with another word in a string using regex.

    Args:
        text (str): The input string.
        old_word (str): The word to replace.
        new_word (str): The replacement word.

    Returns:
        str: The modified string with all occurrences of old_word replaced by new_word.
    """
    # Use \b for word boundaries to ensure whole words are replaced
    pattern = r'\b' + re.escape(old_word) + r'\b'
    return re.sub(pattern, new_word, text)


def split_non_alphanumeric(text):
    """
    Splits a string by non-alphanumeric characters using a regular expression.

    Args:
        text (str): The input string to split.

    Returns:
        list: A list of substrings split by non-alphanumeric characters.
    """
    # Split by any non-alphanumeric character
    pattern = r'[^a-zA-Z0-9]+'
    return [s for s in re.split(pattern, text) if s]


def main():
    """
    Demonstrates the use of regex functions for email extraction, date validation,
    word replacement, and string splitting.
    """
    print("Regular Expression Tasks Demonstration")
    print("=====================================")

    # Task I: Extract email addresses
    sample_text = """
    Contact us at info@cuz.com or www.cuz.co.zw
    Invalid email: user@.com, valid: rutendogware768@gmail.com 
    """
    emails = extract_emails(sample_text)
    print("\nTask I: Extracted Email Addresses:")
    if emails:
        for email in emails:
            print(f"- {email}")
    else:
        print("No email addresses found.")

    # Task II: Validate dates
    test_dates = ["2025-09-09", "2023-02-29", "2024-02-29", "2025-13-01", "2025-04-31"]
    print("\nTask II: Date Validation (YYYY-MM-DD):")
    for date in test_dates:
        result = "Valid" if validate_date(date) else "Invalid"
        print(f"Date {date}: {result}")

    # Task III: Replace words
    sample_sentence = "The quick brown fox jumps over the quick lazy dog."
    old_word = "quick"
    new_word = "swift"
    modified_sentence = replace_word(sample_sentence, old_word, new_word)
    print("\nTask III: Word Replacement:")
    print(f"Original: {sample_sentence}")
    print(f"Modified: {modified_sentence}")

    # Task IV: Split by non-alphanumeric characters
    sample_split_text = "Hello, World! This_is-a+test@string#2025"
    split_result = split_non_alphanumeric(sample_split_text)
    print("\nTask IV: Split by Non-Alphanumeric Characters:")
    print(f"Input: {sample_split_text}")
    print(f"Split result: {split_result}")


# Execute the program
if _name_ == "_main_":
    main()

  QUESTION 10
import socket
import threading
import time


def run_server(host='127.0.0.1', port=12345):
    """Server function that listens for connections and sends a greeting"""
    try:
        # Create a TCP socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Allow address reuse
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # Bind to the specified host and port
        server_socket.bind((host, port))

        # Listen for incoming connections (max 5 queued connections)
        server_socket.listen(5)
        print(f"Server listening on {host}:{port}")

        while True:
            try:
                # Accept a connection
                client_socket, client_address = server_socket.accept()
                print(f"Connection from {client_address}")

                try:
                    # Send greeting message
                    message = "Hello from server!"
                    client_socket.sendall(message.encode('utf-8'))
                    print(f"Sent message to {client_address}")

                except socket.error as e:
                    print(f"Error sending data to {client_address}: {e}")

                finally:
                    # Close the client connection
                    client_socket.close()
                    print(f"Connection with {client_address} closed")

            except socket.error as e:
                print(f"Error accepting connection: {e}")

    except socket.error as e:
        print(f"Server error: {e}")

    finally:
        # Clean up
        if 'server_socket' in locals():
            server_socket.close()
            print("Server socket closed")


def run_client(host='127.0.0.1', port=12345):
    """Client function that connects to server and receives message"""
    try:
        # Create a TCP socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Connect to the server
        print(f"Connecting to server at {host}:{port}...")
        client_socket.connect((host, port))
        print("Connected to server!")

        try:
            # Receive data from server
            data = client_socket.recv(1024)
            if data:
                message = data.decode('utf-8')
                print(f"Received message from server: {message}")
            else:
                print("No data received from server")

        except socket.error as e:
            print(f"Error receiving data: {e}")

    except socket.error as e:
        print(f"Connection error: {e}")

    finally:
        # Clean up
        if 'client_socket' in locals():
            client_socket.close()
            print("Client socket closed")


if _name_ == "_main_":
    # Start server in a separate thread
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    # Give server time to start
    time.sleep(0.5)

    # Run client
    run_client()

    # Wait for server thread to finish (though it runs indefinitely)

QUESTION 11
 import requests

# Define the API URL
url = "https://api.example.com/data"

# Send the GET request
response = requests.get(url)

# Check if the request was successful (status code 200)
if response.status_code == 200:
    # Parse the JSON response
    data = response.json()
    print(data)
else:
    print("Request failed with status code:", response.status_code)

import sqlite3

# Step 1: Connect to the database (creates the file if it doesn't exist)
connection = sqlite3.connect("my_database.db")

# Step 2: Create a cursor object to interact with the database
cursor = connection.cursor()

# Step 3: Execute SQL commands (e.g., creating a table)
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
''')

# Step 4: Commit changes (if any data was inserted or updated)
connection.commit()

# Step 5: Close the connection when done
connection.close()