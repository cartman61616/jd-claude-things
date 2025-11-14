#!/usr/bin/env python3
"""
QR Code Generator for Testing Content Validation Libraries

Generates various types of QR codes with different content patterns
commonly used for validation testing.
"""

import qrcode
import os
from typing import List, Dict

def generate_qr_code(data: str, filename: str, error_correction=qrcode.constants.ERROR_CORRECT_M):
    """Generate a QR code and save it as PNG"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=error_correction,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    print(f"Generated: {filename} with content: {data[:50]}{'...' if len(data) > 50 else ''}")

def main():
    # Create output directory
    output_dir = "test_qr_codes"
    os.makedirs(output_dir, exist_ok=True)

    # Test cases for different content types
    test_cases = [
        # URLs
        ("https://www.example.com", "url_simple.png"),
        ("https://subdomain.example.com/path/to/page?param=value&other=123", "url_complex.png"),
        ("http://insecure-site.com", "url_http.png"),
        ("https://very-long-domain-name-for-testing-purposes.example.com/extremely/long/path/with/many/segments/and/parameters?param1=value1&param2=value2&param3=value3", "url_very_long.png"),

        # Email addresses
        ("mailto:test@example.com", "email_simple.png"),
        ("mailto:user.name+tag@subdomain.example.org?subject=Test&body=Hello", "email_complex.png"),

        # Phone numbers
        ("tel:+1-555-123-4567", "phone_us.png"),
        ("tel:+44-20-7946-0958", "phone_uk.png"),
        ("tel:5551234567", "phone_simple.png"),

        # WiFi credentials
        ("WIFI:T:WPA;S:TestNetwork;P:password123;H:false;;", "wifi_wpa.png"),
        ("WIFI:T:WEP;S:OldNetwork;P:oldpass;H:true;;", "wifi_wep.png"),
        ("WIFI:T:nopass;S:OpenNetwork;;;", "wifi_open.png"),

        # SMS
        ("sms:+1-555-123-4567", "sms_simple.png"),
        ("sms:+1-555-123-4567:Hello from QR code", "sms_with_message.png"),

        # Geographic coordinates
        ("geo:37.7749,-122.4194", "geo_simple.png"),
        ("geo:37.7749,-122.4194,10", "geo_with_altitude.png"),
        ("geo:0,0", "geo_null_island.png"),

        # Calendar events
        ("BEGIN:VEVENT\nSUMMARY:Test Meeting\nDTSTART:20241016T140000Z\nDTEND:20241016T150000Z\nEND:VEVENT", "calendar_event.png"),

        # Contact information (vCard)
        ("BEGIN:VCARD\nVERSION:3.0\nFN:John Doe\nTEL:+1-555-123-4567\nEMAIL:john@example.com\nEND:VCARD", "vcard_contact.png"),

        # Plain text
        ("Hello, World!", "text_simple.png"),
        ("This is a longer text message that spans multiple words and contains various characters: 123!@#$%^&*()", "text_complex.png"),

        # Numbers and special cases
        ("123456789", "numeric_simple.png"),
        ("", "empty_content.png"),
        ("Special chars: àáâãäåæçèéêë ñòóôõö ùúûüý", "text_unicode.png"),

        # JSON data
        ('{"name":"John","age":30,"city":"New York"}', "json_simple.png"),

        # Bitcoin address (for cryptocurrency validation)
        ("bitcoin:1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa", "bitcoin_address.png"),

        # Large data (to test size limits)
        ("A" * 1000, "large_data_1k.png"),
        ("B" * 2900, "large_data_max.png"),  # Near QR code limit

        # Malformed/edge cases
        ("http://", "malformed_url.png"),
        ("mailto:", "malformed_email.png"),
        ("tel:", "malformed_phone.png"),
        ("   whitespace test   ", "whitespace_text.png"),
        ("Line1\nLine2\nLine3", "multiline_text.png"),

        # Security test cases
        ("javascript:alert('xss')", "potential_xss.png"),
        ("data:text/html,<script>alert('test')</script>", "data_uri.png"),
        ("file:///etc/passwd", "file_protocol.png"),
    ]

    # Generate all QR codes
    for data, filename in test_cases:
        try:
            filepath = os.path.join(output_dir, filename)
            generate_qr_code(data, filepath)
        except Exception as e:
            print(f"Error generating {filename}: {e}")

    # Generate QR codes with different error correction levels
    test_data = "https://example.com/error-correction-test"
    for level, name in [
        (qrcode.constants.ERROR_CORRECT_L, "error_correct_L.png"),
        (qrcode.constants.ERROR_CORRECT_M, "error_correct_M.png"),
        (qrcode.constants.ERROR_CORRECT_Q, "error_correct_Q.png"),
        (qrcode.constants.ERROR_CORRECT_H, "error_correct_H.png"),
    ]:
        filepath = os.path.join(output_dir, name)
        generate_qr_code(test_data, filepath, level)

    print(f"\nGenerated {len(test_cases) + 4} QR codes in '{output_dir}' directory")
    print("\nTest categories included:")
    print("- URLs (simple, complex, long, malformed)")
    print("- Email addresses")
    print("- Phone numbers")
    print("- WiFi credentials")
    print("- SMS messages")
    print("- Geographic coordinates")
    print("- Calendar events")
    print("- Contact information (vCard)")
    print("- Plain text (various lengths and formats)")
    print("- JSON data")
    print("- Cryptocurrency addresses")
    print("- Large data payloads")
    print("- Security test cases")
    print("- Different error correction levels")

if __name__ == "__main__":
    main()