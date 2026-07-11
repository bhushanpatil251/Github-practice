#!/usr/bin/env python3
"""Demo module showing environment variables and simple functions."""

import os


API_KEY = os.getenv("API_KEY")
PASSWORD = os.getenv("DB_PASSWORD")
DATABASE_URL = os.getenv("DATABASE_URL")


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def greet(name):
    """Print a greeting message."""
    print(f"Hello, {name}!")


def connect():
    """Display the configured database URL."""
    print("Connecting to database...")
    print(DATABASE_URL)


if __name__ == "__main__":
    greet("Bhushan")
    connect()
    