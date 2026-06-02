import os
import time
from crypto import aes128, aes256, chacha20
from otp import sha256_otp, hmac_otp, totp

# --- Configuration ---
TEST_FILE = "test_data/large_dummy_file.bin"
ENC_FILE = "storage/encrypted_files/experiment.enc"
DEC_FILE = "storage/decrypted_files/experiment_restored.bin"

def create_large_test_file(size_mb=10):
    """Creates a 10MB dummy file so the CPU has to work hard enough to be measured."""
    if not os.path.exists(TEST_FILE):
        print(f"Creating {size_mb}MB test file for realistic measurements...")
        os.makedirs("test_data", exist_ok=True)
        # Generates random byte data
        with open(TEST_FILE, "wb") as f:
            f.write(os.urandom(size_mb * 1024 * 1024))
        print("Test file created.\n")

def run_otp_cycle(algo_id):
    """Runs generation and verification for the selected OTP algorithm."""
    if algo_id == "A1":
        secret = sha256_otp.generate_secret()
        code = sha256_otp.generate_otp(secret)
        sha256_otp.verify_otp(secret, code)
    elif algo_id == "A2":
        secret = hmac_otp.generate_hmac_secret()
        counter = 1
        code = hmac_otp.generate_otp(secret, counter)
        hmac_otp.verify_otp(secret, code, counter)
    elif algo_id == "A3":
        secret = totp.generate_totp_secret()
        code = totp.generate_otp(secret)
        totp.verify_otp(secret, code)

def run_crypto_cycle(algo_id):
    """Runs encryption and decryption for the selected Crypto algorithm."""
    if algo_id == "B1":
        key = aes128.generate_aes128_key()
        aes128.encrypt_file(TEST_FILE, ENC_FILE, key)
        aes128.decrypt_file(ENC_FILE, DEC_FILE, key)
    elif algo_id == "B2":
        key = aes256.generate_aes256_key()
        aes256.encrypt_file(TEST_FILE, ENC_FILE, key)
        aes256.decrypt_file(ENC_FILE, DEC_FILE, key)
    elif algo_id == "B3":
        key = chacha20.generate_chacha20_key()
        chacha20.encrypt_file(TEST_FILE, ENC_FILE, key)
        chacha20.decrypt_file(ENC_FILE, DEC_FILE, key)

def run_experiments():
    create_large_test_file(10) # 10MB file
    
    # Your project's defined algorithms
    otps = {"A1": "SHA-256", "A2": "HMAC", "A3": "TOTP"}
    cryptos = {"B1": "AES-128", "B2": "AES-256", "B3": "ChaCha20"}

    print("Starting Automated Experiment for all 9 Combinations...\n")
    
    for otp_id, otp_name in otps.items():
        for crypto_id, crypto_name in cryptos.items():
            combo_name = f"{otp_id} + {crypto_id}"
            print(f"--- Running {combo_name} ({otp_name} & {crypto_name}) ---")
            
            # Execute the algorithms. 
            # Our decorator is secretly logging everything to results.csv!
            run_otp_cycle(otp_id)
            run_crypto_cycle(crypto_id)
            
            # Give the CPU a tiny 0.1s rest between heavy tasks for accurate baseline readings
            time.sleep(0.1) 
            print(f"{combo_name} complete.\n")
            
    print("All 9 combinations finished! Your results.csv is fully populated.")

if __name__ == "__main__":
    run_experiments()
