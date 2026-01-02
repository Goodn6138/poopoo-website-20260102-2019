# Poopoo Website

A minimal Flask application that serves a single placeholder page called the **Poopoo website**. The project includes:

- **app.py** – The Flask backend (contains the provided code snippet). It renders an HTML page directly from a string.
- **index.html** – A static version of the same page; useful if you later switch to `render_template`.
- **requirements.txt** – Lists the required Python package (`Flask`).
- **README.md** – This documentation.

## How to run

1. **Clone the repository** and navigate into the project directory.
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Flask server:
   ```bash
   python app.py
   ```
4. Open a web browser and go to `http://127.0.0.1:5000/` to see the Poopoo website.

## Project Structure

```
.
├── app.py          # Flask application with the provided snippet
├── index.html      # Static HTML version of the page
├── requirements.txt# Python dependencies
└── README.md       # Project documentation
```

Feel free to expand the site, add more routes, or replace the inline HTML with proper template files.
