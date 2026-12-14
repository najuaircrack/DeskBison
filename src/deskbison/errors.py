"""Errors shared by DeskBison model and training backends."""


class UnsupportedFeatureError(NotImplementedError):
    """A recognized operation is unavailable on the selected backend."""
