"""
Application state and global instances.

This module holds the global instances of services and repositories that are
initialized at application startup. This avoids circular dependencies by providing
a central place for shared components to be stored and accessed.
"""

from .services.portfolio_service import PortfolioService

portfolio_service = PortfolioService()
