import hashlib
import hmac


def seeded_auth_token(client, service, seed):
    """Return an HMAC-SHA256 auth token for the client+service pair, keyed by seed."""
    message = f'{client}\x00{service}'.encode()
    return hmac.new(seed.encode(), message, hashlib.sha256).hexdigest()
