#!/usr/bin/env python3
"""
Simple HTTP server to serve local Monaco OSM files.
Run this script and it will serve files from the local-data directory.
"""

import http.server
import socketserver
import os
import sys
from pathlib import Path

# Configuration
PORT = 8081
DIRECTORY = "local-data"

def main():
    # Ensure the data directory exists
    data_dir = Path(DIRECTORY)
    if not data_dir.exists():
        print(f"Creating {DIRECTORY} directory...")
        data_dir.mkdir(exist_ok=True)
        
    # Check if Monaco file exists
    monaco_file = data_dir / "monaco-latest.osm.pbf"
    if not monaco_file.exists():
        print(f"\nMonaco file not found at {monaco_file}")
        print("You can download it with:")
        print(f"  cd {DIRECTORY}")
        print("  wget http://download.geofabrik.de/europe/monaco-latest.osm.pbf")
        print("\nOr create a symlink to an existing file:")
        print(f"  ln -s /path/to/your/monaco.osm.pbf {monaco_file}")
    
    # Change to the data directory
    os.chdir(DIRECTORY)
    
    # Create and start the server
    handler = http.server.SimpleHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"\nServing files from {os.getcwd()} at http://localhost:{PORT}/")
        print(f"Monaco file will be available at: http://localhost:{PORT}/monaco-latest.osm.pbf")
        print("Press Ctrl+C to stop the server")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == "__main__":
    main()
