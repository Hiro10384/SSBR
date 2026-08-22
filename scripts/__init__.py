"""English SSBR runtime package."""

import os


# Every standalone import from this project must preserve the English runtime
# contract; callers may still override the locale explicitly before import.
os.environ.setdefault("SSBR_LOCALE", "en")
