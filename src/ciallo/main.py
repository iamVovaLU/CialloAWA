"""
ciallo.main | 入口
"""

#
import sys
#
from ciallo.errors import UnknownPlatformError
from ciallo.context import SUPPORTED_PLATFORMS

def main() -> None:
    if sys.platform not in SUPPORTED_PLATFORMS:
        raise UnknownPlatformError(f"unsupported platform: {sys.platform}")