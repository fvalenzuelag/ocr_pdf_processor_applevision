#!/usr/bin/env python3
"""
Encryption Utilities for Secure OCR Output
Encrypt and decrypt OCR results for maximum security
"""

import os
import base64
from pathlib import Path
from typing import Optional, Tuple
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import argparse


class SecureEncryption:
    """Secure encryption utilities for OCR results"""
    
    def __init__(self, key_file: Optional[str] = None):
        self.key_file = key_file or "encryption.key"
        self.key = None
        self.cipher = None
    
    def generate_key(self) -> bytes:
        """Generate a new encryption key"""
        key = Fernet.generate_key()
        self.key = key
        self.cipher = Fernet(key)
        return key
    
    def generate_key_from_password(self, password: str, salt: Optional[bytes] = None) -> bytes:
        """
        Generate encryption key from password using PBKDF2
        
        Args:
            password: Password string
            salt: Optional salt (generated if not provided)
            
        Returns:
            Encryption key
        """
        if salt is None:
            salt = os.urandom(16)
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        self.key = key
        self.cipher = Fernet(key)
        return key
    
    def save_key(self, key: bytes, key_file: Optional[str] = None) -> str:
        """Save encryption key to file"""
        key_path = key_file or self.key_file
        with open(key_path, 'wb') as f:
            f.write(key)
        print(f"Encryption key saved to: {key_path}")
        return key_path
    
    def load_key(self, key_file: Optional[str] = None) -> bytes:
        """Load encryption key from file"""
        key_path = key_file or self.key_file
        if not os.path.exists(key_path):
            raise FileNotFoundError(f"Key file not found: {key_path}")
        
        with open(key_path, 'rb') as f:
            key = f.read()
        
        self.key = key
        self.cipher = Fernet(key)
        return key
    
    def encrypt_text(self, text: str) -> bytes:
        """Encrypt text string"""
        if self.cipher is None:
            raise ValueError("No cipher initialized. Generate or load a key first.")
        
        return self.cipher.encrypt(text.encode('utf-8'))
    
    def decrypt_text(self, encrypted_data: bytes) -> str:
        """Decrypt text string"""
        if self.cipher is None:
            raise ValueError("No cipher initialized. Load a key first.")
        
        decrypted_bytes = self.cipher.decrypt(encrypted_data)
        return decrypted_bytes.decode('utf-8')
    
    def encrypt_file(self, input_file: str, output_file: str) -> str:
        """
        Encrypt a text file
        
        Args:
            input_file: Path to input text file
            output_file: Path to output encrypted file
            
        Returns:
            Path to encrypted file
        """
        if self.cipher is None:
            raise ValueError("No cipher initialized. Generate or load a key first.")
        
        # Read input file
        with open(input_file, 'r', encoding='utf-8') as f:
            text = f.read()
        
        # Encrypt text
        encrypted_data = self.encrypt_text(text)
        
        # Write encrypted data
        with open(output_file, 'wb') as f:
            f.write(encrypted_data)
        
        print(f"File encrypted: {input_file} -> {output_file}")
        return output_file
    
    def decrypt_file(self, input_file: str, output_file: str) -> str:
        """
        Decrypt an encrypted file
        
        Args:
            input_file: Path to encrypted file
            output_file: Path to output decrypted file
            
        Returns:
            Path to decrypted file
        """
        if self.cipher is None:
            raise ValueError("No cipher initialized. Load a key first.")
        
        # Read encrypted file
        with open(input_file, 'rb') as f:
            encrypted_data = f.read()
        
        # Decrypt data
        decrypted_text = self.decrypt_text(encrypted_data)
        
        # Write decrypted text
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(decrypted_text)
        
        print(f"File decrypted: {input_file} -> {output_file}")
        return output_file
    
    def secure_encrypt_ocr_result(self, text: str, output_file: str, 
                                 use_password: bool = False, password: Optional[str] = None) -> Tuple[str, str]:
        """
        Securely encrypt OCR result with automatic key management
        
        Args:
            text: OCR extracted text
            output_file: Output file path
            use_password: Whether to use password-based encryption
            password: Password for encryption (required if use_password=True)
            
        Returns:
            Tuple of (encrypted_file_path, key_file_path)
        """
        # Generate or load key
        if use_password:
            if not password:
                raise ValueError("Password required for password-based encryption")
            key = self.generate_key_from_password(password)
        else:
            key = self.generate_key()
        
        # Save key
        key_file = f"{output_file}.key"
        self.save_key(key, key_file)
        
        # Encrypt and save text
        encrypted_data = self.encrypt_text(text)
        with open(output_file, 'wb') as f:
            f.write(encrypted_data)
        
        print(f"OCR result encrypted and saved to: {output_file}")
        print(f"Encryption key saved to: {key_file}")
        print("⚠️  IMPORTANT: Store the key file securely and separately from the encrypted data!")
        
        return output_file, key_file


def main():
    """Main CLI interface for encryption utilities"""
    parser = argparse.ArgumentParser(description="Encryption Utilities for OCR Results")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Generate key command
    key_parser = subparsers.add_parser('generate-key', help='Generate encryption key')
    key_parser.add_argument('-o', '--output', default='encryption.key', 
                           help='Output key file (default: encryption.key)')
    key_parser.add_argument('--password', help='Generate key from password')
    
    # Encrypt command
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt text file')
    encrypt_parser.add_argument('input_file', help='Input text file to encrypt')
    encrypt_parser.add_argument('output_file', help='Output encrypted file')
    encrypt_parser.add_argument('-k', '--key-file', default='encryption.key', 
                               help='Encryption key file')
    
    # Decrypt command
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt file')
    decrypt_parser.add_argument('input_file', help='Input encrypted file')
    decrypt_parser.add_argument('output_file', help='Output decrypted file')
    decrypt_parser.add_argument('-k', '--key-file', default='encryption.key', 
                               help='Encryption key file')
    
    # Secure encrypt command
    secure_parser = subparsers.add_parser('secure-encrypt', help='Securely encrypt OCR result')
    secure_parser.add_argument('text_file', help='Text file to encrypt')
    secure_parser.add_argument('output_file', help='Output encrypted file')
    secure_parser.add_argument('--password', help='Use password-based encryption')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        if args.command == 'generate-key':
            encryption = SecureEncryption()
            if args.password:
                key = encryption.generate_key_from_password(args.password)
            else:
                key = encryption.generate_key()
            encryption.save_key(key, args.output)
            
        elif args.command == 'encrypt':
            encryption = SecureEncryption()
            encryption.load_key(args.key_file)
            encryption.encrypt_file(args.input_file, args.output_file)
            
        elif args.command == 'decrypt':
            encryption = SecureEncryption()
            encryption.load_key(args.key_file)
            encryption.decrypt_file(args.input_file, args.output_file)
            
        elif args.command == 'secure-encrypt':
            encryption = SecureEncryption()
            with open(args.text_file, 'r', encoding='utf-8') as f:
                text = f.read()
            encryption.secure_encrypt_ocr_result(
                text, 
                args.output_file, 
                use_password=bool(args.password),
                password=args.password
            )
        
    except Exception as e:
        print(f"Error: {e}")
        exit(1)


if __name__ == "__main__":
    main()
