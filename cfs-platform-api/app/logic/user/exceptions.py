class UserAlreadyExistsError(Exception):
    """Raised when trying to create a user that already exists."""
    pass

class AuthenticationError(Exception):
    """Raised when trying to authenticate with invalid credentials."""
    pass
