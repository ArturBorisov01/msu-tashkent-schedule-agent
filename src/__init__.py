"""
Edupage Schedule AI Agent

An AI-powered assistant for fetching and querying MSU Tashkent schedules from Edupage.
"""

__version__ = "1.0.0"
__author__ = "MSU Tashkent"

from .edupage_tool import get_available_groups, get_schedule_from_edupage, get_unique_subjects

__all__ = [
    "get_available_groups",
    "get_schedule_from_edupage", 
    "get_unique_subjects"
]
