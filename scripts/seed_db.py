#!/usr/bin/env python3
"""Seed the database with sample data."""
import asyncio
import asyncpg
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/app")

async def seed():
    conn = await asyncpg.connect(DATABASE_URL)
    try:
        print("🌱 Seeding database...")
        # Add project-specific seed data here
        print("✅ Database seeded successfully!")
    finally:
        await conn.close()

if __name__ == "__main__":
    asyncio.run(seed())
