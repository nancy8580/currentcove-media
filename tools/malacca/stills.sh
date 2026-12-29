python3 render.py st/s "$1" 2>&1 | grep -v "^CON.*GPU stall" | head -20
