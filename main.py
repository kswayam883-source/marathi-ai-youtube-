
"""Marathi AI YouTube Automation - starter"""

import os
from datetime import datetime, timezone

def main():
    print("=" * 45)
    print("MARATHI AI YOUTUBE AUTOMATION")
    print("=" * 45)

    print("Status: Automation project started")
    print("Time:", datetime.now(timezone.utc).isoformat())

    required_secrets = [
        "GEMINI_API_KEY",
        "YOUTUBE_CLIENT_ID",
        "YOUTUBE_CLIENT_SECRET",
        "YOUTUBE_REFRESH_TOKEN",
    ]

    missing = [
        key for key in required_secrets
        if not os.getenv(key)
    ]

    if missing:
        print("\nSetup required:")
        for key in missing:
            print("-", key, "is not configured yet")
        print("\nNo video has been uploaded.")
        return

    print("\nAll required credentials are configured.")
    print("Next step: connect script, voice and video generation.")

if __name__ == "__main__":
    main()
