# Shout-Out Board

A real-time appreciation and recognition platform for any organization. Built with Streamlit.

## Overview

**Shout-Out Board** is a simple, visible way for people to recognize each other's positive actions—live, lightweight, and authentic—without turning recognition into performance pressure.

Perfect for:
- Companies (startups to enterprises)
- Schools and universities
- Nonprofits
- Factories and manufacturing
- Hospitals and healthcare
- Retail organizations
- Remote and hybrid teams

## Features

### Core Functionality

- **Recognition Form**: Create shout-outs by selecting/mentioning people or teams
- **Value Tags**: Organization-defined tags (Collaboration, Reliability, Creativity, etc.)
- **Real-Time Feed**: Live display of recognitions as they're submitted
- **Display Modes**: Live Feed, Spotlight, Rotation, Quiet Mode
- **Flexible Visibility**: Public, Group-only, or Private-to-recipient

### Key Principles

- **Human-Focused**: No public leaderboards by default
- **No Gamification Pressure**: Focus on moments, not competition
- **Safe & Moderation-Ready**: Built-in content filtering and admin controls
- **Privacy-Conscious**: Configurable visibility and retention
- **Universal**: Works for any organization type or culture

### Admin Features

- **Value Tag Management**: Define and customize organization values
- **User Management**: Add and manage users
- **Analytics**: Aggregated insights (values, participation trends)
- **Moderation**: Approve, edit, or archive recognitions

## Installation

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Access the application**:
   - The app will automatically open in your default web browser
   - If not, navigate to `http://localhost:8501`

## Usage

### Creating a Recognition

1. Navigate to "✨ Create Recognition" in the sidebar
2. Enter recipient name or @mention
3. Write an appreciation message
4. Select value tags (optional but encouraged)
5. Choose visibility level
6. Submit!

### Viewing the Feed

- **Live Feed**: See all recognitions in chronological order
- **Spotlight**: View the most recent recognition highlighted
- **Filter**: Filter by recipient or value tag
- **Rotation**: Cycle through recognitions (for display modes)

### Admin Settings

1. Navigate to "⚙️ Admin Settings"
2. Enter admin password (default: `admin123`, set via `ADMIN_PASSWORD` env var)
3. Manage value tags
4. View analytics
5. Manage users

## Application Structure

```
Shout Out/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore            # Git ignore file
├── .streamlit/
│   └── config.toml       # Streamlit configuration
└── data/                 # Data storage (created automatically)
    ├── recognitions.json  # Recognition data
    ├── value_tags.json    # Value tags configuration
    └── users.json         # User list
```

## Configuration

### Environment Variables

- `ADMIN_PASSWORD`: Admin password (default: `admin123`)

### Default Value Tags

The app comes with default value tags that can be customized:
- Collaboration
- Reliability
- Creativity
- Service
- Leadership
- Learning
- Kindness
- Innovation

Admins can add, remove, or modify these tags to match their organization's values.

## Display Modes

### Live Feed
- Newest recognitions appear instantly
- Chronological display
- Suitable for web and mobile

### Spotlight
- One message highlighted at a time
- Best for shared screens and displays
- Auto-rotates to latest recognition

### Rotation
- Cycles through recognitions and values
- Great for TV displays and kiosks
- Continuous rotation

### Quiet Mode
- Subtle visuals, no animations
- 24/7 safe for displays
- Minimal distraction

## Technical Details

### Data Model

```json
{
  "id": 1,
  "sender": "John Doe",
  "recipient": "Jane Smith",
  "message": "Great work on the project!",
  "valueTags": ["Collaboration", "Leadership"],
  "visibility": "public",
  "status": "approved",
  "timestamp": "2024-01-15T10:30:00",
  "reactions": []
}
```

### Storage

- Data is stored in JSON files in the `data/` directory
- Easy to backup and migrate
- Can be extended to use databases for production

### Real-Time Updates

- Streamlit automatically refreshes when data changes
- For true real-time (WebSocket), consider extending with additional libraries
- Shared displays can auto-refresh at intervals

## Deployment

### Local Development

Run directly:
```bash
streamlit run app.py
```

### Streamlit Cloud

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Set main file: `app.py`
5. Add secrets (if needed):
   ```toml
   ADMIN_PASSWORD = "your_password_here"
   ```
6. Deploy!

### Docker

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## Future Enhancements

Possible extensions:
- Database integration (PostgreSQL, MySQL)
- Real-time WebSocket updates
- Email digests
- Slack/Teams integrations
- Mobile app
- Advanced analytics
- Approval workflows
- Reaction system
- Team-level recognition

## Philosophy

This platform is designed to be:
- **Universal**: Works for any organization type
- **Flexible**: Adapts to different cultures and values
- **Safe**: Privacy-conscious, moderation-ready
- **Simple**: Easy to use and understand
- **Meaningful**: Focus on authentic recognition

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## License

This project is open source and available for use.

## Acknowledgments

Built with [Streamlit](https://streamlit.io/) - an open-source Python framework for building web apps.

---

**Shout-Out Board** - Making appreciation visible, meaningful, and safe—wherever people work or learn.
