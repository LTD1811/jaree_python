"""
Pytest configuration and fixtures
"""

import pytest
from fastapi.testclient import TestClient

from src.main import app


@pytest.fixture
def client():
    """Create a test client"""
    return TestClient(app)


@pytest.fixture
def sample_config():
    """Sample configuration for tests"""
    return {
        "test_mode": True,
        "debug": True,
    }
