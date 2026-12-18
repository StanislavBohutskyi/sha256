import hashlib


def get_sha256_hash(text: str) -> str:
    """Обчислює SHA-256 геш для переданого рядка у шістнадцятковому форматі."""
    hash_object = hashlib.sha256(text.encode("utf-8"))
    return hash_object.hexdigest()


def main() -> None:
    user_input = input("Введіть текст для хешування: ")
    hashed_value = get_sha256_hash(user_input)
    print(f"SHA-256 геш: {hashed_value}")


if __name__ == "__main__":
    main()
