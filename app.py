"""
Shout-Out Board
A real-time appreciation and recognition platform for any organization
Built with Streamlit
"""

import streamlit as st
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import pandas as pd
from pathlib import Path
import os

# Page configuration
st.set_page_config(
    page_title="Shout-Out Board",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
        margin-bottom: 2rem;
    }
    .recognition-card {
        padding: 1.5rem;
        border-radius: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .recognition-card h3 {
        color: white;
        margin-bottom: 0.5rem;
    }
    .tag {
        display: inline-block;
        background-color: rgba(255,255,255,0.3);
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        margin: 0.25rem;
        font-size: 0.85rem;
    }
    .stButton>button {
        border-radius: 5px;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# Data storage paths
DATA_DIR = Path("data")
RECOGNITIONS_FILE = DATA_DIR / "recognitions.json"
VALUE_TAGS_FILE = DATA_DIR / "value_tags.json"
USERS_FILE = DATA_DIR / "users.json"

# Initialize data directory
DATA_DIR.mkdir(exist_ok=True)


def init_session_state():
    """Initialize session state variables"""
    if 'recognitions' not in st.session_state:
        st.session_state.recognitions = load_recognitions()
    if 'value_tags' not in st.session_state:
        st.session_state.value_tags = load_value_tags()
    if 'users' not in st.session_state:
        st.session_state.users = load_users()
    if 'is_admin' not in st.session_state:
        st.session_state.is_admin = False
    if 'admin_password' not in st.session_state:
        st.session_state.admin_password = os.getenv('ADMIN_PASSWORD', 'admin123')


def load_recognitions() -> List[Dict]:
    """Load recognitions from JSON file"""
    if RECOGNITIONS_FILE.exists():
        with open(RECOGNITIONS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_recognitions(recognitions: List[Dict]):
    """Save recognitions to JSON file"""
    with open(RECOGNITIONS_FILE, 'w', encoding='utf-8') as f:
        json.dump(recognitions, f, indent=2, ensure_ascii=False, default=str)


def load_value_tags() -> List[str]:
    """Load value tags from JSON file"""
    if VALUE_TAGS_FILE.exists():
        with open(VALUE_TAGS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    # Default tags
    default_tags = [
        "Collaboration", "Reliability", "Creativity", "Service",
        "Leadership", "Learning", "Kindness", "Innovation"
    ]
    save_value_tags(default_tags)
    return default_tags


def save_value_tags(tags: List[str]):
    """Save value tags to JSON file"""
    with open(VALUE_TAGS_FILE, 'w', encoding='utf-8') as f:
        json.dump(tags, f, indent=2, ensure_ascii=False)


def load_users() -> List[str]:
    """Load users from JSON file"""
    if USERS_FILE.exists():
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    # Default users (can be populated later)
    default_users = []
    save_users(default_users)
    return default_users


def save_users(users: List[str]):
    """Save users to JSON file"""
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, indent=2, ensure_ascii=False)


def add_recognition(sender: Optional[str], recipient: str, message: str, value_tags: List[str], visibility: str = "public"):
    """Add a new recognition"""
    recognition = {
        "id": len(st.session_state.recognitions) + 1,
        "sender": sender if sender else "Anonymous",
        "recipient": recipient,
        "message": message,
        "valueTags": value_tags,
        "visibility": visibility,
        "status": "approved",  # Can be "pending" if moderation is enabled
        "timestamp": datetime.now().isoformat(),
        "reactions": []
    }
    st.session_state.recognitions.insert(0, recognition)
    save_recognitions(st.session_state.recognitions)


def filter_recognitions(status: str = "approved", visibility: str = "public") -> List[Dict]:
    """Filter recognitions by status and visibility"""
    filtered = [
        r for r in st.session_state.recognitions
        if r.get('status') == status and r.get('visibility') == visibility
    ]
    return filtered


def display_recognition_card(recognition: Dict):
    """Display a recognition card"""
    timestamp = datetime.fromisoformat(recognition['timestamp'])
    time_ago = get_time_ago(timestamp)
    
    st.markdown(f"""
    <div class="recognition-card">
        <h3>🎉 {recognition['recipient']}</h3>
        <p style="font-size: 1.1rem; margin: 1rem 0;">{recognition['message']}</p>
        <div style="margin: 1rem 0;">
            {" ".join([f'<span class="tag">{tag}</span>' for tag in recognition.get('valueTags', [])])}
        </div>
        <div style="font-size: 0.9rem; opacity: 0.9;">
            From: {recognition['sender']} • {time_ago}
        </div>
    </div>
    """, unsafe_allow_html=True)


def get_time_ago(timestamp: datetime) -> str:
    """Get human-readable time ago"""
    delta = datetime.now() - timestamp
    if delta.days > 0:
        return f"{delta.days} day{'s' if delta.days > 1 else ''} ago"
    elif delta.seconds > 3600:
        hours = delta.seconds // 3600
        return f"{hours} hour{'s' if hours > 1 else ''} ago"
    elif delta.seconds > 60:
        minutes = delta.seconds // 60
        return f"{minutes} minute{'s' if minutes > 1 else ''} ago"
    else:
        return "Just now"


def main():
    """Main application function"""
    init_session_state()
    
    # Header
    st.markdown('<div class="main-header">🎉 Shout-Out Board</div>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #666; margin-bottom: 2rem;">A real-time appreciation and recognition platform</p>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("📋 Navigation")
        page = st.radio(
            "Choose a page:",
            ["🏠 Feed", "✨ Create Recognition", "👥 Users", "⚙️ Admin Settings"],
            key="page_selector"
        )
        
        st.markdown("---")
        st.header("ℹ️ About")
        st.info("""
        **Shout-Out Board** makes appreciation visible and meaningful.
        
        - Recognize colleagues
        - Share positive moments
        - Celebrate values
        - Build community
        """)
    
    # Main content based on selected page
    if page == "🏠 Feed":
        show_feed()
    elif page == "✨ Create Recognition":
        show_create_form()
    elif page == "👥 Users":
        show_users_page()
    elif page == "⚙️ Admin Settings":
        show_admin_settings()


def show_feed():
    """Display the recognition feed"""
    st.header("📺 Live Feed")
    
    # Filter options
    col1, col2, col3 = st.columns(3)
    with col1:
        display_mode = st.selectbox(
            "Display Mode",
            ["Live Feed", "Spotlight", "Rotation", "Quiet Mode"],
            key="display_mode"
        )
    with col2:
        filter_recipient = st.selectbox(
            "Filter by Recipient",
            ["All"] + list(set([r['recipient'] for r in st.session_state.recognitions])),
            key="filter_recipient"
        )
    with col3:
        filter_tag = st.selectbox(
            "Filter by Value Tag",
            ["All"] + st.session_state.value_tags,
            key="filter_tag"
        )
    
    # Get filtered recognitions
    recognitions = filter_recognitions()
    
    # Apply additional filters
    if filter_recipient != "All":
        recognitions = [r for r in recognitions if r['recipient'] == filter_recipient]
    if filter_tag != "All":
        recognitions = [r for r in recognitions if filter_tag in r.get('valueTags', [])]
    
    # Display mode logic
    if display_mode == "Spotlight" and recognitions:
        # Show only the most recent
        st.markdown("### 🌟 Spotlight Recognition")
        display_recognition_card(recognitions[0])
    else:
        # Show all filtered recognitions
        if recognitions:
            st.success(f"Found {len(recognitions)} recognition{'s' if len(recognitions) > 1 else ''}")
            for recognition in recognitions:
                display_recognition_card(recognition)
        else:
            st.info("No recognitions found. Be the first to create one!")


def show_create_form():
    """Show the recognition creation form"""
    st.header("✨ Create Recognition")
    
    with st.form("recognition_form", clear_on_submit=True):
        # Sender (optional)
        sender = st.text_input(
            "Your Name (optional, leave blank for anonymous)",
            key="sender_input"
        )
        
        # Recipient
        recipient = st.text_input(
            "Recipient Name or @mention",
            placeholder="e.g., John Doe or @Team Marketing",
            key="recipient_input"
        )
        
        # Message
        message = st.text_area(
            "Appreciation Message",
            placeholder="Share what they did that was appreciated...",
            height=150,
            key="message_input"
        )
        
        # Value Tags
        st.subheader("Value Tags")
        selected_tags = st.multiselect(
            "Select one or more values (optional but encouraged)",
            st.session_state.value_tags,
            key="tags_input"
        )
        
        # Visibility
        visibility = st.radio(
            "Visibility",
            ["Public", "Group-only", "Private-to-recipient"],
            key="visibility_input"
        )
        
        # Submit button
        submitted = st.form_submit_button("🎉 Submit Recognition", type="primary")
        
        if submitted:
            if not recipient:
                st.error("Please enter a recipient name.")
            elif not message:
                st.error("Please enter an appreciation message.")
            else:
                visibility_lower = visibility.lower().replace("-", "")
                add_recognition(
                    sender=sender if sender else None,
                    recipient=recipient,
                    message=message,
                    value_tags=selected_tags,
                    visibility=visibility_lower
                )
                st.success("🎉 Recognition submitted successfully!")
                st.balloons()


def show_users_page():
    """Show users management page"""
    st.header("👥 Users")
    
    st.info("Users can be added here. For now, you can mention anyone by name in the recognition form.")
    
    # Add user form
    with st.form("add_user_form"):
        new_user = st.text_input("Add User", placeholder="Enter name")
        submitted = st.form_submit_button("Add User")
        
        if submitted and new_user:
            if new_user not in st.session_state.users:
                st.session_state.users.append(new_user)
                save_users(st.session_state.users)
                st.success(f"Added {new_user}")
            else:
                st.warning(f"{new_user} already exists")
    
    # Display users
    if st.session_state.users:
        st.subheader("Current Users")
        for user in st.session_state.users:
            st.write(f"👤 {user}")


def show_admin_settings():
    """Show admin settings page"""
    st.header("⚙️ Admin Settings")
    
    # Admin login
    if not st.session_state.is_admin:
        password = st.text_input("Admin Password", type="password", key="admin_pw")
        if st.button("Login"):
            if password == st.session_state.admin_password:
                st.session_state.is_admin = True
                st.success("Logged in as admin")
                st.rerun()
            else:
                st.error("Incorrect password")
        return
    
    st.success("✅ Admin Mode")
    
    # Manage Value Tags
    st.subheader("📋 Manage Value Tags")
    st.write("Current value tags:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Add new tag
        with st.form("add_tag_form"):
            new_tag = st.text_input("Add New Value Tag", key="new_tag_input")
            add_submitted = st.form_submit_button("Add Tag")
            if add_submitted and new_tag:
                if new_tag not in st.session_state.value_tags:
                    st.session_state.value_tags.append(new_tag)
                    save_value_tags(st.session_state.value_tags)
                    st.success(f"Added tag: {new_tag}")
                    st.rerun()
                else:
                    st.warning(f"Tag '{new_tag}' already exists")
    
    with col2:
        # Remove tag
        if st.session_state.value_tags:
            tag_to_remove = st.selectbox(
                "Remove Value Tag",
                st.session_state.value_tags,
                key="remove_tag_select"
            )
            if st.button("Remove Tag"):
                st.session_state.value_tags.remove(tag_to_remove)
                save_value_tags(st.session_state.value_tags)
                st.success(f"Removed tag: {tag_to_remove}")
                st.rerun()
    
    # Display current tags
    if st.session_state.value_tags:
        st.write("**Current Tags:**")
        for tag in st.session_state.value_tags:
            st.write(f"- {tag}")
    
    st.markdown("---")
    
    # Analytics
    st.subheader("📊 Analytics")
    
    if st.session_state.recognitions:
        recognitions = filter_recognitions()
        
        # Most recognized values
        all_tags = []
        for r in recognitions:
            all_tags.extend(r.get('valueTags', []))
        
        if all_tags:
            tag_counts = pd.Series(all_tags).value_counts()
            st.write("**Most Recognized Values:**")
            st.bar_chart(tag_counts)
        
        # Recognition count
        st.metric("Total Recognitions", len(recognitions))
        st.metric("Unique Recipients", len(set([r['recipient'] for r in recognitions])))
    else:
        st.info("No data available yet")
    
    st.markdown("---")
    
    # Logout
    if st.button("Logout"):
        st.session_state.is_admin = False
        st.rerun()


if __name__ == "__main__":
    main()
