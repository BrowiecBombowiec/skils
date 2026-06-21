#!/usr/bin/env python3
"""
Main entry point for Mailer application.

Usage:
    python main.py              # Run Flask dev server
    python main.py --test       # Run tests
"""

import sys
import logging
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from mailer.web import create_app

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """Main entry point."""
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        # Run tests
        import subprocess
        result = subprocess.run(['pytest', 'tests/', '-v', '--cov=mailer'])
        sys.exit(result.returncode)
    else:
        # Run Flask app
        app = create_app()
        logger.info("Starting Mailer Flask application...")
        logger.info("Visit: http://localhost:5000")
        app.run(debug=True, host='localhost', port=5000)


if __name__ == '__main__':
    main()
