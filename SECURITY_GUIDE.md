# Security Guide for OCR Project

## 🔐 Key Management and Security

This OCR project is designed with security as a top priority. **No encryption keys are shared or hardcoded** in the codebase. All keys are generated locally and must be managed securely by the user.

## 🔑 How to Obtain Personal Keys

### Method 1: Generate Random Key (Recommended)

```bash
# Generate a new random encryption key
python3 encryption_utils.py generate-key -o my_personal_key.key

# This creates a cryptographically secure random key
```

### Method 2: Generate Key from Password

```bash
# Generate key from your personal password
python3 encryption_utils.py generate-key --password "your_secure_password" -o my_password_key.key

# This uses PBKDF2 with 100,000 iterations for security
```

### Method 3: Programmatic Key Generation

```python
from encryption_utils import SecureEncryption

# Generate random key
encryption = SecureEncryption()
key = encryption.generate_key()
encryption.save_key(key, "my_key.key")

# Or generate from password
key = encryption.generate_key_from_password("your_password")
encryption.save_key(key, "my_password_key.key")
```

## 🛡️ Security Best Practices

### 1. Key Storage
- **NEVER** commit encryption keys to version control
- Store keys in a secure location (password manager, encrypted drive)
- Use different keys for different projects/datasets
- Backup keys securely (encrypted backup)

### 2. Password Security
- Use strong, unique passwords (minimum 12 characters)
- Include uppercase, lowercase, numbers, and symbols
- Consider using a password manager
- Never use the same password for multiple purposes

### 3. File Security
- Encrypt sensitive OCR results immediately after processing
- Store encrypted files and keys separately
- Use secure deletion for temporary files
- Regular security audits of stored data

## 🔒 Encryption Methods Available

### Random Key Encryption (Most Secure)
```bash
# Generate random key
python3 encryption_utils.py generate-key -o secure.key

# Encrypt file
python3 encryption_utils.py encrypt input.txt encrypted.bin -k secure.key
```

### Password-Based Encryption (User-Friendly)
```bash
# Encrypt with password
python3 encryption_utils.py secure-encrypt input.txt encrypted.bin --password "your_password"
```

## 📁 Secure File Management

### Directory Structure
```
project/
├── encryption.key          # Your personal key (NEVER share)
├── encrypted_data.bin     # Encrypted OCR results
├── clean_text_output/     # Clean text (can be deleted after encryption)
└── batch_output/          # Raw OCR (can be deleted after encryption)
```

### Recommended Workflow
1. **Process PDFs** → Generate OCR results
2. **Extract clean text** → Create readable text files
3. **Encrypt immediately** → Secure sensitive data
4. **Delete unencrypted files** → Remove plain text
5. **Store keys separately** → Keep encryption keys safe

## 🚨 Security Warnings

### ⚠️ CRITICAL: Never Share These Files
- `*.key` files (encryption keys)
- `*.bin` files (encrypted data without keys)
- Any files containing passwords or secrets

### ⚠️ CRITICAL: Key Management
- **Lose your key = Lose your data forever**
- **Share your key = Anyone can decrypt your data**
- **Use weak passwords = Vulnerable to attacks**

## 🔧 Security Configuration

### Environment Variables (Optional)
```bash
# Set custom key location
export OCR_KEY_FILE="/secure/path/to/your/key.key"

# Set custom password (not recommended)
export OCR_PASSWORD="your_password"  # Use with caution
```

### Custom Key Locations
```python
# Use custom key file location
encryption = SecureEncryption(key_file="/secure/path/to/key.key")
```

## 🛠️ Troubleshooting Security Issues

### Lost Key Recovery
- **Random keys**: Cannot be recovered (by design)
- **Password keys**: Can be regenerated with same password
- **Backup**: Always backup keys securely

### Key Verification
```bash
# Verify key file exists and is readable
python3 -c "
from encryption_utils import SecureEncryption
try:
    encryption = SecureEncryption()
    key = encryption.load_key('your_key.key')
    print('Key loaded successfully')
except Exception as e:
    print(f'Key error: {e}')
"
```

## 📋 Security Checklist

- [ ] Generated personal encryption key
- [ ] Stored key in secure location
- [ ] Encrypted all sensitive OCR results
- [ ] Deleted unencrypted files
- [ ] Backed up encryption key securely
- [ ] Verified encryption/decryption works
- [ ] Never shared keys or passwords
- [ ] Used strong, unique passwords

## 🔍 Security Audit

### Check for Exposed Keys
```bash
# Search for potential hardcoded secrets
grep -r "password\|key\|secret\|token" . --exclude-dir=.git
```

### Verify No Shared Keys
- All keys are generated locally
- No hardcoded credentials in code
- No shared keys in repository
- Each user generates their own keys

## 📞 Security Support

If you discover a security issue:
1. **Do not** share the issue publicly
2. **Do not** commit sensitive data
3. **Immediately** rotate any compromised keys
4. **Contact** the project maintainer privately

---

**Remember**: Security is your responsibility. This tool provides the encryption capabilities, but you must manage your keys securely.
