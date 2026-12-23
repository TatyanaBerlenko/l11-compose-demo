# Client for the demo: run it (Run in PyCharm) while the app is running.
# It sends three requests to our server and prints the answers.
import httpx

URL = "http://localhost:8080/books"  # the app in Docker Compose

# 1. Add a book
response = httpx.post(URL, json={"title": "Dune", "year": 1965})
print("POST Dune:", response.status_code, response.json())

# 2. A book without a title: the database rejects it
response = httpx.post(URL, json={"year": 1965})
print("POST without title:", response.status_code, response.json())

# 3. All books
response = httpx.get(URL)
print("GET /books:", response.status_code, response.json())
