"""
Supabase Configuration Module
Initializes and exports the Supabase client for use across the application.
"""

import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get Supabase credentials from environment variables
SUPABASE_URL: str | None = os.environ.get("SUPABASE_URL")
SUPABASE_KEY: str | None = os.environ.get("SUPABASE_KEY")
SUPABASE_SECRET_KEY: str | None = os.environ.get("SUPABASE_SECRET_KEY")

# Validate that required environment variables are set
if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError(
        "Missing required Supabase credentials. "
        "Please ensure SUPABASE_URL and SUPABASE_KEY are set in your .env file."
    )

# Create Supabase client instance (using public key for client operations)
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Create admin client with service role key (for server-side operations with elevated privileges)
supabase_admin: Client = create_client(SUPABASE_URL, SUPABASE_SECRET_KEY) if SUPABASE_SECRET_KEY else None

def get_supabase_client() -> Client:
    """
    Returns the standard Supabase client instance.
    Use this for regular client-side operations.
    
    Returns:
        Client: Supabase client instance
    """
    return supabase

def get_supabase_admin_client() -> Client:
    """
    Returns the Supabase admin client with elevated privileges.
    Use this only for server-side operations that require service role access.
    
    Returns:
        Client: Supabase admin client instance
        
    Raises:
        ValueError: If SUPABASE_SECRET_KEY is not configured
    """
    if not supabase_admin:
        raise ValueError(
            "Admin client not available. "
            "Please ensure SUPABASE_SECRET_KEY is set in your .env file."
        )
    return supabase_admin

# Made with Bob
