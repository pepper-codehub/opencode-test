#!/usr/bin/env python3
"""
Simple script to output system time
"""

import datetime
import time

def main():
    # Get current time in different formats
    now = datetime.datetime.now()
    
    print("=" * 50)
    print("System Time Information")
    print("=" * 50)
    
    print(f"1. Full date/time: {now}")
    print(f"2. Date only: {now.date()}")
    print(f"3. Time only: {now.time()}")
    print(f"4. ISO format: {now.isoformat()}")
    print(f"5. Timestamp: {time.time()}")
    print(f"6. Formatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"7. Timezone: {now.astimezone().tzinfo}")
    
    print("=" * 50)
    print(f"Script created: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

if __name__ == "__main__":
    main()
