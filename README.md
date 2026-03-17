# 🔗 URL Shortener

A web app built with Python and Flask that shortens long URLs and tracks how many times each link is clicked.

## Features

- Paste any long URL and get a short link instantly
- Click the short link to be redirected to the original
- Tracks click count for every link
- Stores all links in a local SQLite database
- Clean dark-themed web UI
- Handles duplicate URLs (same URL always gets the same short code)
- Custom 404 page for invalid short links

## Demo

![URL Shortener screenshot](screenshot.png)

```
Input:  https://www.example.com/some/very/long/path?with=query&params=too
Output: http://localhost:5000/aB3xZ9
```

## Installation

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/url-shortener.git
cd url-shortener
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the app**
```bash
python app.py
```

**4. Open in browser**
```
http://localhost:5000
```

## Project Structure

```
url-shortener/
├── app.py               # Main Flask application
├── requirements.txt     # Python dependencies
├── templates/
│   ├── index.html       # Home page
│   └── 404.html         # Not found page
└── urls.db              # SQLite database (auto-created on first run)
```

## How it works

1. User submits a long URL via the form
2. Flask generates a random 6-character code (e.g. `aB3xZ9`)
3. The code and original URL are saved to SQLite
4. When someone visits `/aB3xZ9`, Flask looks up the original URL and redirects them
5. The click counter increments on every redirect

## What I learned

- Building web apps with Flask (routes, templates, forms)
- Storing and querying data with SQLite
- Jinja2 templating for dynamic HTML
- Handling GET and POST requests
- Redirects and HTTP status codes

## License

MIT
