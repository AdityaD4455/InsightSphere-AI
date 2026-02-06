"""
Authentication Module
Provides secure login functionality for InsightSphere AI
"""
import streamlit as st
import hashlib
import os
from typing import Optional


class AuthManager:
    """
    Authentication manager for InsightSphere AI
    Supports password-based and environment variable authentication
    """
    
    def __init__(self):
        # Default admin credentials (change these!)
        self.default_username = "admiral"
        self.default_password_hash = self._hash_password("galactic2025")
        
        # Load from environment if available
        self.admin_username = os.getenv('ADMIN_USERNAME', self.default_username)
        self.admin_password_hash = os.getenv('ADMIN_PASSWORD_HASH', self.default_password_hash)
    
    def _hash_password(self, password: str) -> str:
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_credentials(self, username: str, password: str) -> bool:
        """
        Verify user credentials
        
        Args:
            username: Username to verify
            password: Password to verify
            
        Returns:
            True if credentials are valid
        """
        password_hash = self._hash_password(password)
        return (
            username == self.admin_username and 
            password_hash == self.admin_password_hash
        )
    
    def login_form(self) -> bool:
        """
        Display login form and handle authentication
        
        Returns:
            True if successfully authenticated
        """
        st.markdown(
            '<h1 style="text-align:center; color:#00D4FF; font-family:Orbitron;">'
            '🛰️ INSIGHTSPHERE AI</h1>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<p style="text-align:center; color:#888; margin-bottom:50px;">'
            'Secure Access Portal</p>',
            unsafe_allow_html=True
        )
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.markdown('<div style="background:rgba(20,20,30,0.8); padding:30px; border-radius:15px; border:1px solid #00D4FF;">', unsafe_allow_html=True)
            
            with st.form("login_form"):
                st.markdown("#### 🔐 Authentication Required")
                username = st.text_input("Username", placeholder="Enter username")
                password = st.text_input("Password", type="password", placeholder="Enter password")
                
                col_btn1, col_btn2 = st.columns(2)
                with col_btn1:
                    submit = st.form_submit_button("🚀 Access System", use_container_width=True)
                with col_btn2:
                    demo = st.form_submit_button("🎮 Demo Mode", use_container_width=True)
                
                if submit:
                    if self.verify_credentials(username, password):
                        st.session_state.authenticated = True
                        st.session_state.username = username
                        st.success("✅ Authentication successful!")
                        st.rerun()
                        return True
                    else:
                        st.error("❌ Invalid credentials")
                        return False
                
                if demo:
                    st.session_state.authenticated = True
                    st.session_state.username = "demo_user"
                    st.info("🎮 Entering demo mode...")
                    st.rerun()
                    return True
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Info section
            with st.expander("ℹ️ Default Credentials"):
                st.code(f"Username: {self.default_username}\nPassword: galactic2025")
                st.caption("⚠️ Change these in production!")
        
        return False


def check_authentication() -> bool:
    """
    Check if user is authenticated and show login if not
    
    Returns:
        True if authenticated
    """
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    
    if not st.session_state.authenticated:
        auth_manager = AuthManager()
        return auth_manager.login_form()
    
    return True


def logout():
    """Logout current user"""
    st.session_state.authenticated = False
    if 'username' in st.session_state:
        del st.session_state.username
    st.rerun()


def get_current_user() -> Optional[str]:
    """Get currently logged in username"""
    return st.session_state.get('username', None)
