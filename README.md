# 📚 BookFinder

A modern web application for searching and discovering books using the Open Library API. Built with Flask and featuring a beautiful, responsive UI.

## Features

- 🔍 **Book Search**: Search for books by title using the Open Library API
- 📖 **Detailed Information**: View book title, author, publication date, and publisher
- 🖼️ **Book Covers**: Display book cover images for visual identification
- 🎨 **Modern UI**: Beautiful gradient design with smooth animations and responsive layout
- 📱 **Mobile Friendly**: Fully responsive design that works on all devices

## Screenshots

The application features a modern purple gradient background with a clean white container, styled tables, and smooth hover effects.

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Steps

1. Clone the repository:
```bash
git clone https://github.com/yourusername/BookFinder.git
cd BookFinder
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Flask application:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Enter a book title in the search box and click "Search"

4. Browse through the results displayed in a beautiful table format with book covers

## Project Structure

```
BookFinder/
├── app.py                 # Main Flask application
├── templates/
│   └── index.html        # HTML template with embedded CSS
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
└── LICENSE              # MIT License
```

## Technologies Used

- **Backend**: Flask (Python web framework)
- **API**: Open Library Search API
- **Frontend**: HTML5, CSS3
- **HTTP Client**: requests library

## API Information

This project uses the [Open Library API](https://openlibrary.org/developers/api) for book data and cover images. The API is free to use and doesn't require authentication.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Created with ❤️ for book lovers everywhere.

## Acknowledgments

- [Open Library](https://openlibrary.org/) for providing free book data and cover images
- Flask community for the excellent web framework
