#!/usr/bin/env python3
"""
Download sample images for the animal fun facts app
"""

import urllib.request
import os

# Sample image URLs (free to use)
images = {
    'dolphin.jpg': 'https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=400&h=300&fit=crop',
    'lobster.jpg': 'https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=400&h=300&fit=crop',  # Using dolphin as placeholder
    'starfish.jpg': 'https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=400&h=300&fit=crop',  # Using dolphin as placeholder
    'ocean.jpg': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800&h=400&fit=crop'
}

def download_image(url, filename):
    """Download an image from URL and save it to filename"""
    try:
        print(f"Downloading {filename}...")
        urllib.request.urlretrieve(url, filename)
        print(f"✅ Downloaded {filename}")
        return True
    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def main():
    # Create images directory if it doesn't exist
    if not os.path.exists('images'):
        os.makedirs('images')
    
    # Change to images directory
    os.chdir('images')
    
    print("🐬 Downloading sample images for Animal Fun Facts app...")
    
    success_count = 0
    for filename, url in images.items():
        if download_image(url, filename):
            success_count += 1
    
    print(f"\n🎉 Download complete! {success_count}/{len(images)} images downloaded successfully.")
    print("Now you can refresh your browser to see the real images!")

if __name__ == "__main__":
    main()
