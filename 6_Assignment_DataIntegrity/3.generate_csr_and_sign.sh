#!/bin/bash

# Define paths for your private key, CSR, certificate and files to sign
PRIVATE_KEY="mykey.key"
CSR_FILE="6.myrequest.csr"
CERT_FILE="7.mycert.crt"
DATA_FILE="8.datacatalog_descriptionfile.ttl"
SIGNATURE_FILE="9.data-catalog.sha256.sign"

# Check if openssl is installed
if ! command -v openssl &> /dev/null; then
    echo "Error: openssl is not installed. Please install it first."
    exit 1
fi

# Generate CSR if private key exists but CSR doesn't
if [ -f "$PRIVATE_KEY" ] && [ ! -f "$CSR_FILE" ]; then
    echo "Generating Certificate Signing Request (CSR)..."
    openssl req -new -key "$PRIVATE_KEY" -out "$CSR_FILE" \
        -subj "/C=ES/O=Charles University/CN=Pau Azpeitia"
    echo "CSR generated and saved to $CSR_FILE"
fi

# Generate self-signed certificate if it doesn't exist
if [ ! -f "$CERT_FILE" ]; then
    echo "Generating self-signed certificate (valid for 365 days)..."
    openssl x509 -req -days 365 -in "$CSR_FILE" -signkey "$PRIVATE_KEY" -out "$CERT_FILE"
    echo "Certificate generated and saved to $CERT_FILE"
fi

# Sign the data catalog file
if [ -f "$DATA_FILE" ]; then
    echo "Creating SHA-256 signature of the data catalog..."
    openssl dgst -sha256 -sign "$PRIVATE_KEY" -out "$SIGNATURE_FILE" "$DATA_FILE"
    echo "Signature generated and saved to $SIGNATURE_FILE"
else
    echo "Error: Data catalog file $DATA_FILE not found!"
    exit 1
fi

echo "All operations completed successfully!"