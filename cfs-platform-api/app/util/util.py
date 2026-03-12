import hashlib
import random
import string

class Util:
    @staticmethod
    def generate_random_string(length: int) -> str:
        chars = string.ascii_letters + string.digits
        return ''.join(random.choices(chars, k=length))

    @staticmethod
    def generate_sha256_hash(text: str) -> str:
        return hashlib.sha256(text.encode('utf-8')).hexdigest()
