# Static Site Generator

A lightweight Python static site generator that converts Markdown content into a complete HTML website.

## Features

- Converts Markdown files into HTML pages
- Reuses a shared HTML template for consistent layouts
- Copies static assets into the generated site
- Produces a deployable static website in a public directory

## Project Structure

```text
.
├── content/       # Markdown source files
├── static/        # Images, stylesheets, and other assets
├── template.html  # Base HTML template
├── src/           # Generator source code
├── docs/          # Generated static website
└── main.sh        # Build script
```

## Getting Started

### Prerequisites

- Python 3

### Build the Site

From the project root, run:

```sh
./main.sh
```

The generated website will be available in the `docs/` directory.

### Serve Locally

To preview the site with a local HTTP server:

```sh
cd docs
python3 -m http.server 8888
```

Then open `http://localhost:8888` in your browser.

## Usage

1. Add or edit Markdown files in `content/`.
2. Add stylesheets, images, or scripts to `static/`.
3. Update `template.html` to change the shared page layout.
4. Run `./main.sh` to rebuild the website.

## License

This project is for learning and personal use.
