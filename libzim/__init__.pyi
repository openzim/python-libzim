from libzim import (
    illustration,  # pyright: ignore[reportUnusedImport]
    reader,  # pyright: ignore[reportUnusedImport]
    version,  # pyright: ignore[reportUnusedImport]
)

__all__ = ["illustration", "reader", "version"]

try:
    from libzim import writer as writer

    __all__.append("writer")
except ImportError:
    pass

try:
    from libzim import search as search
    from libzim import suggestion as suggestion

    __all__.extend(["search", "suggestion"])
except ImportError:
    pass
