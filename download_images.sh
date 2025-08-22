#!/bin/bash

echo "🐬 Downloading proper animal images for Animal Fun Facts app..."

# Create images directory if it doesn't exist
mkdir -p images

# Change to images directory
cd images

# Download specific animal images - each with a different, appropriate image
echo "Downloading dolphin.jpg (ocean dolphin)..."
curl -L -o dolphin.jpg "https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=400&h=300&fit=crop"

echo "Downloading lobster.jpg (red lobster)..."
curl -L -o lobster.jpg "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=300&fit=crop"

echo "Downloading starfish.jpg (starfish on beach)..."
curl -L -o starfish.jpg "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=300&fit=crop"

echo "Downloading ocean.jpg (beautiful ocean waves)..."
curl -L -o ocean.jpg "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800&h=400&fit=crop"

echo "🎉 Download complete!"
echo "Now you can refresh your browser to see the real animal images!"
