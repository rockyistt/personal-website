#!/usr/bin/env python3
import shutil
import os

source = r"C:\UT Journey\美式证件照_2.jpg"
dest = r"C:\UT Journey\Projects for VScode\personal-website\public\profile.jpg"

# Create public directory if it doesn't exist
os.makedirs(os.path.dirname(dest), exist_ok=True)

# Copy the file
try:
    shutil.copy2(source, dest)
    print(f"✅ Image copied successfully")
    print(f"Source: {source}")
    print(f"Destination: {dest}")
    print(f"File size: {os.path.getsize(dest)} bytes")
except Exception as e:
    print(f"❌ Error: {e}")
