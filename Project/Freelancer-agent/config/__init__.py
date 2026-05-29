"""
Configuration package for Freelancer Agent
"""

from .supabase_config import (
    supabase,
    supabase_admin,
    get_supabase_client,
    get_supabase_admin_client,
    SUPABASE_URL,
    SUPABASE_KEY
)

__all__ = [
    'supabase',
    'supabase_admin',
    'get_supabase_client',
    'get_supabase_admin_client',
    'SUPABASE_URL',
    'SUPABASE_KEY'
]


