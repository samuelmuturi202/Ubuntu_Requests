#!/usr/bin/env python3
"""
Ubuntu-Inspired Image Fetcher
Wisdom of Ubuntu: "I am because we are"

This script connects to the global community of the internet, 
respectfully fetches shared image resources, and organizes them 
for later appreciation.
"""

import os
import requests
from urllib.parse import urlparse, unquote
from pathlib import Path

def create_directory(directory_name):
    """
    Create directory if it doesn't exist (with Ubuntu spirit of community organization)
    """
    try:
        os.makedirs(directory_name, exist_ok=True)
        print(f"📁 Directory '{directory_name}' is ready for community sharing")
        return True
    except OSError as e:
        print(f"❌ Error creating directory: {e}")
        return False

def extract_filename(url, content_type):
    """
    Extract appropriate filename from URL or generate one (with Ubuntu respect for resources)
    """
    # Try to get filename from URL path
    parsed_url = urlparse(url)
    path = unquote(parsed_url.path)
    filename = os.path.basename(path)
    
    # If no filename in URL, generate one
    if not filename or '.' not in filename:
        # Get file extension from content type if available
        extension = ".jpg"  # default
        if content_type:
            if "jpeg" in content_type or "jpg" in content_type:
                extension = ".jpg"
            elif "png" in content_type:
                extension = ".png"
            elif "gif" in content_type:
                extension = ".gif"
            elif "webp" in content_type:
                extension = ".webp"
        filename = f"ubuntu_image_{hash(url) % 10000}{extension}"
    elif '%' in filename:
        # Decode URL-encoded filenames
        filename = unquote(filename)
    
    return filename

def fetch_image(url):
    """
    Fetch image from URL with Ubuntu principles of respect and community
    """
    print(f"\n🌐 Connecting to the community at: {url}")
    
    try:
        # Respectful request with headers
        headers = {
            'User-Agent': 'UbuntuImageFetcher/1.0 (Community Project)'
        }
        
        # Make the request with timeout to respect community resources
        response = requests.get(url, headers=headers, timeout=10)
        
        # Check for HTTP errors (respect the server's response)
        response.raise_for_status()
        
        # Check if content is an image
        content_type = response.headers.get('content-type', '')
        if not content_type.startswith('image/'):
            print("❌ The URL does not point to an image resource")
            return False
        
        # Get filename and prepare to save
        filename = extract_filename(url, content_type)
        filepath = os.path.join("Fetched_Images", filename)
        
        # Save the image (sharing for later appreciation)
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✅ Successfully fetched and saved: {filename}")
        print(f"📊 Size: {len(response.content)} bytes")
        print(f"📁 Location: {filepath}")
        return True
        
    except requests.exceptions.Timeout:
        print("❌ Connection timeout - please try again later")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error - please check your internet connection")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error: {e} - the server couldn't fulfill the request")
    except requests.exceptions.RequestException as e:
        print(f"❌ An error occurred: {e}")
    except IOError as e:
        print(f"❌ Error saving file: {e}")
    
    return False

def main():
    """
    Main function embodying Ubuntu philosophy
    """
    print("=" * 60)
    print("           UBUNTU-INSPIRED IMAGE FETCHER")
    print("=" * 60)
    print('In the spirit of Ubuntu: "I am because we are"')
    print("\nThis tool connects to the global community,")
    print("respectfully fetches shared resources,")
    print("and organizes them for later appreciation.")
    print("=" * 60)
    
    # Create directory for community sharing
    if not create_directory("Fetched_Images"):
        return
    
    while True:
        try:
            print("\nPlease enter an image URL (or 'quit' to exit):")
            url = input("> ").strip()
            
            if url.lower() in ['quit', 'exit', 'q']:
                print("\n🙏 Thank you for participating in our community!")
                print("The fetched images are available for sharing in 'Fetched_Images/'")
                break
            
            if not url:
                print("⚠️  Please enter a valid URL")
                continue
            
            # Validate URL format
            if not url.startswith(('http://', 'https://')):
                print("⚠️  Please enter a valid URL starting with http:// or https://")
                continue
            
            # Fetch the image with Ubuntu spirit
            fetch_image(url)
            
        except KeyboardInterrupt:
            print("\n\n🖐️  Operation cancelled by user")
            print("Thank you for using the Ubuntu Image Fetcher!")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()