# 💬 Quote Generator with History

### A Python Flask-Based Web Application with External API Integration

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-orange?logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-Styling-blue?logo=css3)
![API](https://img.shields.io/badge/API-Integration-purple)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 📌 1. Project Overview

The **Quote Generator with History** is a web-based application developed using Python Flask, HTML, CSS, and SQLite.

The application fetches random inspirational quotes from an external API and displays them to users through an interactive web interface.

Whenever a user generates a new quote, the application retrieves the quote and its author's name from the external API. The fetched information is then stored in an SQLite database as quote history.

Users can view their previously generated quotes, generate new quotes, and clear their saved history.

This project demonstrates the integration of external APIs, backend development, database connectivity, and dynamic frontend rendering.

## 🎯 2. Project Objective

The main objective of this project is to develop an interactive quote generator that retrieves random quotes from an external API and maintains a history of previously generated quotes.

The project focuses on:

- Understanding external API integration.
- Fetching random data from an API.
- Sending HTTP requests using Python.
- Processing JSON responses.
- Handling API responses and errors.
- Storing retrieved information in an SQLite database.
- Displaying saved quote history.
- Connecting frontend and backend components.
- Developing an interactive web application using Flask.

## ✨ 3. Key Features

### 1. Random Quote Generation
Users can generate new inspirational quotes using an interactive button.

### 2. External API Integration
The application connects to the DummyJSON Quotes API to retrieve random quotes.

### 3. Dynamic Quote Display
Fetched quotes and their authors are processed and displayed through the application interface.

### 4. Quote History
Previously generated quotes are automatically saved in the database.

### 5. Persistent Data Storage
Quote history remains available even after refreshing the browser or restarting the application.

### 6. Timestamp Recording
Each saved quote includes the date and time when it was generated.

### 7. History Display
Users can view up to the 20 most recently generated quotes.

### 8. Clear History
Users can clear their saved quote history using the Clear History option.

### 9. Error Handling
The application handles API connection failures, invalid responses, and incomplete quote information.

### 10. Responsive User Interface
The application provides a clean and responsive design using HTML and CSS.

## 🛠️ 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Requests | Sending HTTP requests to external APIs |
| SQLite | Storing quote history |
| HTML5 | Frontend structure |
| CSS3 | Styling and layout |
| Jinja2 | Dynamic HTML rendering |
| JSON | Processing API responses |
| DummyJSON API | Providing random quotes |
| VS Code | Development environment |
| GitHub | Source code management |

## 🌐 5. External API Used

**API Name:** DummyJSON Quotes API

**API Endpoint:**

https://dummyjson.com/quotes/random

The application uses this endpoint to retrieve a random quote.

### API Response

The API provides information in JSON format, including:

- Quote
- Author
- Quote ID

Example response structure:

```json
{
  "id": 1,
  "quote": "Example inspirational quote.",
  "author": "Example Author"
}
```

The application extracts the quote and author from the JSON response and uses the information to generate the quote history entry.

## 📂 6. Project Folder Structure

```text
Quote-Generator-with-History/
│
├── app.py
│
├── requirements.txt
│
├── quotes.db
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

**Note:** The `quotes.db` database file is automatically generated when the application is first executed.

### File Description

**app.py**
- Contains the main Flask application.
- Defines the application routes.
- Connects to the external Quotes API.
- Retrieves and processes JSON responses.
- Initializes the SQLite database.
- Saves fetched quotes into the database.
- Retrieves quote history.
- Handles history deletion.
- Manages API errors.

**requirements.txt**
- Contains the Python dependencies.
- Specifies Flask and Requests libraries.

**quotes.db**
- SQLite database used to store quote history.
- Stores quote text, author, and timestamp.

**templates/index.html**
- Contains the frontend HTML structure.
- Displays the quote generator interface.
- Provides the Generate New Quote button.
- Displays previously generated quotes.
- Provides the Clear History option.
- Uses Jinja2 for dynamic content rendering.

**static/style.css**
- Contains the application's styling.
- Defines background colors, typography, and layout.
- Styles the quote cards and buttons.
- Implements responsive design.
- Provides interactive hover effects.

## ⚙️ 7. System Requirements

The following tools and software are required:

- Python 3.x
- Visual Studio Code
- Flask framework
- Requests library
- SQLite database
- Google Chrome or another modern web browser
- Active internet connection for API communication

## 🚀 8. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Arshi-yaaaa/Quote-Generator-with-History.git
```

### Step 2: Open the Project Folder

```bash
cd Quote-Generator-with-History
```

Open the folder using Visual Studio Code.

### Step 3: Install Dependencies

Execute the following command in the terminal:

```bash
py -m pip install -r requirements.txt
```

This installs the Flask and Requests libraries.

### Step 4: Run the Application

Execute:

```bash
py app.py
```

The Flask development server will start.

### Step 5: Open the Application

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

The Quote Generator application will now be available locally.

## 🔄 9. Application Workflow

The application follows a frontend, backend, external API, and database workflow.

1. The user opens the Quote Generator application.
2. The frontend displays the quote generation interface.
3. The user clicks the Generate New Quote button.
4. The browser sends an HTTP POST request to the Flask backend.
5. Flask sends an HTTP GET request to the external DummyJSON Quotes API.
6. The API returns a random quote in JSON format.
7. Python processes the API response and extracts the quote and author.
8. The fetched quote is stored in the SQLite database.
9. The application redirects the user to the homepage.
10. Flask retrieves the saved quote history from the database.
11. The frontend displays the updated history.

## 🧠 10. Backend Implementation

The backend is developed using Python Flask.

### Flask Application

Flask is used to manage the application routes and handle communication between the frontend, external API, and database.

### Routing

The application contains three main routes.

**Home Route (`/`)**
- Handles GET requests.
- Retrieves previously generated quotes.
- Displays the quote history.

**New Quote Route (`/new-quote`)**
- Handles POST requests.
- Sends a request to the external Quotes API.
- Processes the returned JSON information.
- Saves the quote into the SQLite database.
- Redirects the user to the homepage.

**Clear History Route (`/clear-history`)**
- Handles POST requests.
- Deletes saved quote history from the database.
- Redirects the user to the homepage.

### API Request Handling

The Python Requests library is used to communicate with the external API.

The application uses:
- `requests.get()` to retrieve quote information.
- `response.raise_for_status()` to detect unsuccessful HTTP responses.
- `response.json()` to process the API response.
- A timeout to avoid waiting indefinitely for an API response.

### Error Handling

The application handles:
- Network connection errors.
- API request failures.
- Invalid API responses.
- Missing quote or author information.

## 🗄️ 11. Database Implementation

SQLite is used to maintain the history of generated quotes.

The database is automatically initialized when the application starts.

### Database Table: quote_history

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Unique quote identifier |
| quote | TEXT | Retrieved quote |
| author | TEXT | Quote author |
| created_at | TEXT | Date and time of generation |

### SQL Operations Used

**CREATE TABLE**

Creates the quote history table if it does not already exist.

**INSERT**

Stores newly retrieved quotes and their authors in the database.

**SELECT**

Retrieves saved quotes and displays them in descending order of insertion.

**DELETE**

Removes all saved quote history when the user chooses Clear History.

### Data Persistence

SQLite provides persistent storage for the application.

This ensures that previously generated quotes remain available even after the application is restarted.

## 🎨 12. Frontend Implementation

The frontend is developed using HTML5 and CSS3.

### HTML Components

- Application heading.
- Quote generation section.
- Generate New Quote button.
- Quote history section.
- Saved quote cards.
- Author information.
- Date and time information.
- Clear History button.
- Success and error messages.

### CSS Components

- Gradient header background.
- Modern quote card design.
- Rounded containers.
- Typography and spacing.
- Responsive layout.
- Interactive buttons.
- Hover effects.
- Mobile-friendly styling.

## 🧪 13. Testing and Verification

The application was designed to support the following tests.

| Test Case | Expected Result |
|---|---|
| Open the application | Quote generator interface displayed |
| Generate a new quote | Random quote retrieved from API |
| Fetch quote information | Quote and author displayed |
| Generate multiple quotes | Multiple history entries saved |
| Refresh the webpage | Previous history remains available |
| Restart the application | Saved history remains available |
| Clear history | All saved entries deleted |
| API unavailable | Error message displayed |
| API returns incomplete data | Invalid response handled |

## 🔐 14. Error Handling and Data Management

Basic error handling and database management techniques are implemented.

- API requests use a timeout.
- HTTP errors are detected using response status checking.
- Missing quote information is handled.
- Database queries use parameterized values.
- Database connections are managed using context managers.
- API errors are logged by the Flask application.
- User-friendly feedback messages are displayed.
- Quote history is stored persistently using SQLite.

## 📸 15. Application Output

The application successfully provides an interactive quote generation interface.

Users can:

- Generate random inspirational quotes.
- View the fetched quote and author.
- Save generated quotes automatically.
- View previously generated quotes.
- Check when each quote was generated.
- Clear their saved quote history.

The application demonstrates how external data can be retrieved, processed, stored, and displayed through a web interface.

## 📚 16. Learning Outcomes

Through this project, I gained practical experience in:

- Developing web applications using Python Flask.
- Integrating external APIs.
- Sending HTTP requests using the Requests library.
- Understanding JSON response structures.
- Extracting information from API responses.
- Handling API errors and network failures.
- Connecting Flask applications with SQLite.
- Performing database INSERT, SELECT, and DELETE operations.
- Implementing persistent data storage.
- Working with Jinja2 templates.
- Connecting frontend and backend components.
- Designing interactive web interfaces using CSS.
- Organizing and managing source code using GitHub.

## 🔮 17. Future Enhancements

The application can be further improved by introducing:

- Favourite quote bookmarking.
- Search functionality for saved quotes.
- Filtering quotes by author.
- Categorizing quotes by topics.
- Copy quote functionality.
- Social media sharing.
- Downloadable quote images.
- User authentication.
- Personalized quote collections.
- Pagination for large quote histories.

## 🏁 18. Conclusion

The Quote Generator with History project successfully demonstrates the integration of Python Flask, external APIs, SQLite, HTML, and CSS to develop an interactive web application.

The application retrieves random quotes from an external API, processes the returned information, and stores the generated quotes in a database.

It also allows users to view their previously generated quotes and manage their saved history.

This project provided valuable practical experience in API integration, backend development, database management, and frontend-backend communication.

## 👩‍💻 19. Developer Information

**Developed by:** Arshiya Thaslim K

**Domain:** Full Stack Development

**Project:** Quote Generator with History

**Internship Organization:** VirtualWorks

**Project Number:** Task 4

**Task ID:** task4

**GitHub Repository:**

https://github.com/Arshi-yaaaa/Quote-Generator-with-History

---
