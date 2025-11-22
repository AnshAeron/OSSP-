import pandas as pd
import random
from faker import Faker

# Initialize Faker for random names
fake = Faker()


genres = [
    "Fiction", "Non-Fiction", "Mystery", "Science", "Fantasy", "Romance",
    "Thriller", "Biography", "Self-help", "History", "Adventure", "Philosophy",
    "Drama", "Poetry", "Horror", "Technology"
]

title_words = [
    "Journey", "Dream", "Secret", "Shadow", "Echo", "Whisper", "Legacy", "Storm",
    "Light", "Path", "Fire", "Memory", "Time", "World", "Truth", "Promise", "Heart",
    "Code", "Gift", "Choice", "Empire", "Garden", "Circle", "Mind", "Mirror"
]

# Number of books to generate
NUM_BOOKS = 1000

books = []

for i in range(1, NUM_BOOKS + 1):
    book_id = f"B{i:04d}"  
    title = f"The {random.choice(title_words)} of {fake.first_name()}"
    author = fake.name()
    genre = random.choice(genres)
    year = random.randint(1900, 2024)
    books.append([book_id, title, author, genre, year])

# Create a DataFrame
df = pd.DataFrame(books, columns=["book_id", "title", "author", "genre", "year"])

# Save as CSV
output_file = "books_dataset.csv"
df.to_csv(output_file, index=False)

print(f"Successfully created {NUM_BOOKS} book entries in '{output_file}'!")
