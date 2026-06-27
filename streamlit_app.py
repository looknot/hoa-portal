import streamlit as st
import requests
import os
from datetime import datetime

# Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")

# Page config
st.set_page_config(
    page_title="HOA Management System",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for mobile-friendly layout
st.markdown("""
<style>
    .stApp {
        max-width: 100%;
    }
    @media (max-width: 768px) {
        .stButton>button {
            width: 100%;
        }
    }
    .main-header {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
    }
    .card {
        background: white;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Session state initialization
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_role' not in st.session_state:
    st.session_state.user_role = None
if 'page' not in st.session_state:
    st.session_state.page = 'login'

# API functions
def login(username, password):
    """Simple login - in production, use proper authentication"""
    # For demo: admin/admin for admin, user/user for member
    if username == "admin" and password == "admin":
        return "admin"
    elif username == "user" and password == "user":
        return "member"
    return None

def get_admin_all():
    """Fetch all admin records"""
    try:
        response = requests.get(f"{API_BASE_URL}/admin/all")
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        st.error(f"Error fetching admin data: {e}")
    return []

def get_member_all():
    """Fetch all member records"""
    try:
        response = requests.get(f"{API_BASE_URL}/member/all")
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        st.error(f"Error fetching member data: {e}")
    return []

def search_admin(search_type, query):
    """Search admin records"""
    try:
        params = {search_type: query}
        response = requests.get(f"{API_BASE_URL}/admin/search", params=params)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        st.error(f"Error searching admin data: {e}")
    return []

def search_member(search_type, query):
    """Search member records"""
    try:
        params = {search_type: query}
        response = requests.get(f"{API_BASE_URL}/member/search", params=params)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        st.error(f"Error searching member data: {e}")
    return []

# Login Page
def login_page():
    st.markdown('<div class="main-header">🏠 HOA Management System</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Login")
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", use_container_width=True):
            role = login(username, password)
            if role:
                st.session_state.logged_in = True
                st.session_state.user_role = role
                st.session_state.page = 'dashboard'
                st.rerun()
            else:
                st.error("Invalid credentials. Use admin/admin or user/user")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.info("Demo credentials:\n- Admin: admin/admin\n- Member: user/user")

# Admin Dashboard
def admin_dashboard():
    st.markdown('<div class="main-header">Admin Dashboard</div>', unsafe_allow_html=True)
    
    # Logout button
    if st.button("Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user_role = None
        st.session_state.page = 'login'
        st.rerun()
    
    # Tabs
    tab1, tab2 = st.tabs(["All Records", "Search"])
    
    with tab1:
        st.subheader("All Admin Records")
        data = get_admin_all()
        
        if data:
            # Display statistics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Records", len(data))
            with col2:
                st.metric("Active (O)", len([r for r in data if r.get('flag') == 'O']))
            with col3:
                st.metric("Restricted (R)", len([r for r in data if r.get('flag') == 'R']))
            with col4:
                total_due = sum(r.get('due', 0) for r in data)
                st.metric("Total Due", f"${total_due:,.2f}")
            
            # Display data table
            st.dataframe(
                data,
                column_config={
                    "account": st.column_config.TextColumn("Account", width="medium"),
                    "address": st.column_config.TextColumn("Address", width="large"),
                    "mailing_address": st.column_config.TextColumn("Mailing Address", width="large"),
                    "owner_name": st.column_config.TextColumn("Owner Name", width="large"),
                    "email": st.column_config.TextColumn("Email", width="medium"),
                    "phone": st.column_config.TextColumn("Phone", width="small"),
                    "flag": st.column_config.TextColumn("Flag", width="small"),
                    "due": st.column_config.NumberColumn("Due", format="$%.2f"),
                    "viol_1yr": st.column_config.NumberColumn("Viol 1yr"),
                    "viol_3yrs": st.column_config.NumberColumn("Viol 3yrs"),
                    "notes": st.column_config.NumberColumn("Notes"),
                },
                use_container_width=True,
                height=400
            )
        else:
            st.warning("No data available")
    
    with tab2:
        st.subheader("Search Records")
        search_type = st.selectbox(
            "Search by",
            ["account", "address", "mailing_address", "owner_name"],
            label_visibility="collapsed"
        )
        query = st.text_input(f"Enter {search_type.replace('_', ' ').title()}")
        
        if st.button("Search", use_container_width=True):
            if query:
                results = search_admin(search_type, query)
                if results:
                    st.success(f"Found {len(results)} records")
                    st.dataframe(results, use_container_width=True)
                else:
                    st.info("No records found")
            else:
                st.warning("Please enter a search query")

# Member Lookup
def member_lookup():
    st.markdown('<div class="main-header">Member Lookup</div>', unsafe_allow_html=True)
    
    # Logout button
    if st.button("Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user_role = None
        st.session_state.page = 'login'
        st.rerun()
    
    # Tabs
    tab1, tab2 = st.tabs(["All Records", "Search"])
    
    with tab1:
        st.subheader("All Member Records")
        data = get_member_all()
        
        if data:
            # Display statistics
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total Members", len(data))
            with col2:
                st.metric("Last Updated", datetime.now().strftime("%Y-%m-%d"))
            
            # Display data table
            st.dataframe(
                data,
                column_config={
                    "account": st.column_config.TextColumn("Account", width="medium"),
                    "address": st.column_config.TextColumn("Address", width="large"),
                    "mailing_address": st.column_config.TextColumn("Mailing Address", width="large"),
                    "owner_name": st.column_config.TextColumn("Owner Name", width="large"),
                },
                use_container_width=True,
                height=400
            )
        else:
            st.warning("No data available")
    
    with tab2:
        st.subheader("Search Members")
        search_type = st.selectbox(
            "Search by",
            ["account", "address", "mailing_address", "owner_name"],
            label_visibility="collapsed"
        )
        query = st.text_input(f"Enter {search_type.replace('_', ' ').title()}")
        
        if st.button("Search", use_container_width=True):
            if query:
                results = search_member(search_type, query)
                if results:
                    st.success(f"Found {len(results)} records")
                    st.dataframe(results, use_container_width=True)
                else:
                    st.info("No records found")
            else:
                st.warning("Please enter a search query")

# Main app logic
def main():
    if not st.session_state.logged_in:
        login_page()
    else:
        if st.session_state.user_role == "admin":
            admin_dashboard()
        else:
            member_lookup()

if __name__ == "__main__":
    main()
