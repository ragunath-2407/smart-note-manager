📝 QuickNote – Smart Notes Manager

QuickNote is a modern, responsive, and feature-rich Notes Management Web Application that helps users create, organize, customize, and manage their notes easily.

Built using HTML, CSS, JavaScript, Python Flask, and SQLite, QuickNote provides a clean user interface with colourful note cards and persistent database storage.

🚀 Live Demo

- Frontend (Netlify): Add your Netlify URL here.
- Backend (Render): Add your Render URL here.

✨ Features

📝 Note Management

- Create and save notes.
- View all saved notes.
- Edit existing notes.
- Delete unwanted notes.
- Automatically display the newest notes first.
- Persistent note storage using SQLite.

🎨 Colour Customization

- Choose different background colours for notes.
- Multiple pastel colour options.
- Customize existing note colours.
- Attractive colourful note cards.
- Filter notes by colour.

📌 Organization

- Organize notes using categories.
- Pin important notes.
- Mark favourite notes.
- Search notes using keywords.
- View notes by category.

🌙 User Interface

- Modern and professional dashboard.
- Light and dark mode.
- Responsive design.
- Smooth animations and transitions.
- Mobile-friendly layout.
- Clean note editor.

📊 Dashboard

- Total notes counter.
- Today's notes statistics.
- Pinned notes count.
- Recent activity.

📥 Additional Features

- Export notes as TXT files.
- Character counter.
- Date and time display.
- Input validation.
- Success and error notifications.

🛠️ Technologies Used

Technology| Purpose
HTML5| Structure
CSS3| Styling and design
JavaScript| Frontend functionality
Python| Backend programming
Flask| REST API development
SQLite| Database management
Netlify| Frontend hosting
Render| Backend hosting
GitHub| Version control

📂 Project Structure

quicknote-smart-notes/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── netlify.toml
├── render.yaml
├── .gitignore
└── README.md

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/quicknote-smart-notes.git

2. Navigate to the Project

cd quicknote-smart-notes

3. Create a Virtual Environment

python -m venv venv

Activate it:

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

4. Install Dependencies

pip install -r backend/requirements.txt

5. Run the Flask Backend

python backend/app.py

6. Open the Frontend

Open the frontend/index.html file using a local development server and configure its API URL to point to the Flask backend.

🔗 API Endpoints

Method| Endpoint| Description
POST| /notes| Create a new note
GET| /notes| Retrieve all notes
PUT| /notes/id| Update a note
DELETE| /notes/id| Delete a note
GET| /health| Backend health check

Additional endpoints may be implemented for pinning, favourites, and filtering.

🗄️ Database

QuickNote uses SQLite for persistent note storage.

Database name: "notes.db"

Required fields:

- id
- text
- created_at

Additional fields support note titles, colours, categories, pinned status, favourites, and updated timestamps.

Database tables are initialized automatically by the Flask application.

🌐 Deployment

Frontend – Netlify

1. Push the project to GitHub.
2. Log in to Netlify.
3. Import the GitHub repository.
4. Set the frontend directory as the publish directory.
5. Deploy the website.
6. Configure the production API URL to point to the Render backend.

Backend – Render

1. Log in to Render.
2. Create a new Web Service.
3. Connect the GitHub repository.
4. Set the backend directory and Python environment.
5. Install dependencies using requirements.txt.
6. Configure the production start command.
7. Configure a persistent disk for SQLite storage.
8. Deploy the backend.
9. Update the frontend API URL with the Render service URL.

Important: Configure CORS to allow requests from your Netlify domain. Render persistent storage must be configured to preserve SQLite data across deployments and restarts.

🔒 Security

- Server-side input validation.
- Parameterized SQLite queries.
- Safe rendering of user-generated content.
- CORS configuration.
- Error handling.
- No secret credentials committed to GitHub.

📸 Screenshots

Add your application screenshots here.

- Dashboard Screenshot
- Colourful Notes Screenshot
- Notes Editor Screenshot
- Mobile Responsive Screenshot

🎯 Project Objective

The main objective of QuickNote is to provide a simple, efficient, and visually attractive platform for creating and managing personal notes with customizable colours and organized storage.

🔮 Future Enhancements

- User authentication.
- Cloud synchronization.
- Reminder notifications.
- Rich text editing.
- Note sharing.
- PDF export.
- Advanced productivity tools.

👨‍💻 Author

Your Name

GitHub: https://github.com/YOUR_USERNAME

📄 License

This project is developed for educational and learning purposes.

---

⭐ If you find this project useful, consider giving it a star on GitHub!
