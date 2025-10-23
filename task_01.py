import hashlib
import array

class BloomFilter:
    def __init__(self, size: int, num_hashes: int):
        self.size = size
        self.bit_array = [0] * size
        self.num_hashes = num_hashes
        
    def _get_hashes(self, item: str):
        hashes = []
        item_bytes = str(item).encode('utf-8')

        for i in range(self.num_hashes):
            hashed_value = hashlib.sha256(item_bytes + str(i).encode('utf-8')).hexdigest()
            index = int(hashed_value, 16) % self.size
            hashes.append(index)
            
        return hashes

    def add(self, item):
        if not item and item != 0:
            return

        for index in self._get_hashes(item):
            self.bit_array[index] = 1

    def check(self, item):
        if not item and item != 0:
            return False

        for index in self._get_hashes(item):
            if self.bit_array[index] == 0:
                return False
        
        return True

# --------------------------------------------------------------------------

def check_password_uniqueness(bloom_filter: BloomFilter, passwords_to_check: list) -> dict:
    results = {}
    
    for password in passwords_to_check:
        is_used = bloom_filter.check(password)
        
        if is_used:
            status = "вже використаний"
        else:
            status = "унікальний"
            
        results[password] = status
        
    return results

# --------------------------------------------------------------------------

if __name__ == "__main__":
    bloom = BloomFilter(size=1000, num_hashes=3)

    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)
        
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest", "", None, 12345]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    for password, status in results.items():
        display_password = f"'{password}'" if password else f"'{str(password)} (некоректне/порожнє)'"
        print(f"Пароль {display_password} - {status}.")

    print("\n--- Результат відповідно до прикладу ---")
    expected_passwords = ["password123", "newpassword", "admin123", "guest"]
    for password in expected_passwords:
        status = results.get(password)
        print(f"Пароль '{password}' - {status}.")