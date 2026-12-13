"""
UUID Generator Utility

This script demonstrates how to generate different versions of Universally 
Unique Identifiers (UUIDs) using Python's built-in 'uuid' module. It includes 
a custom class to make generating and inspecting UUIDs easy and practical for beginners.
"""

import uuid


class UUIDGenerator:
    """A helper class to generate and display various types of UUIDs."""

    @staticmethod
    def generate_v1() -> uuid.UUID:
        """
        Generate a UUID from a host ID, sequence number, and the current time.
        Useful when you need timestamps and uniqueness across computers.
        """
        return uuid.uuid1()

    @staticmethod
    def generate_v3(namespace: uuid.UUID, name: str) -> uuid.UUID:
        """
        Generate a UUID based on the MD5 hash of a namespace identifier and a name.
        Deterministic: the same namespace and name will always produce the same UUID.
        """
        return uuid.uuid3(namespace, name)

    @staticmethod
    def generate_v4() -> uuid.UUID:
        """
        Generate a random UUID. This is the most commonly used version for 
        database primary keys, session tokens, and general unique identifiers.
        """
        return uuid.uuid4()

    @staticmethod
    def generate_v5(namespace: uuid.UUID, name: str) -> uuid.UUID:
        """
        Generate a UUID based on the SHA-1 hash of a namespace identifier and a name.
        Similar to v3, but uses SHA-1 instead of MD5 (preferred for security/collision resistance).
        """
        return uuid.uuid5(namespace, name)

    @staticmethod
    def inspect_uuid(uuid_string: str) -> None:
        """Parse a string representation of a UUID and display its properties."""
        try:
            parsed_uuid = uuid.UUID(uuid_string)
            print(f"\n--- Inspecting UUID: {parsed_uuid} ---")
            print(f"  Version: {parsed_uuid.version}")
            print(f"  Variant: {parsed_uuid.variant}")
            print(f"  Hex:     {parsed_uuid.hex}")
            print(f"  Int:     {parsed_uuid.int}")
        except ValueError as e:
            print(f"Invalid UUID string provided: {e}")


if __name__ == "__main__":
    print("=== Python UUID Generator Demo ==\n")

    # 1. Generate standard random UUIDs (v4)
    print("1. Random UUIDs (Version 4 - Most Common):")
    for i in range(3):
        print(f"   [{i+1}] {UUIDGenerator.generate_v4()}")

    # 2. Generate time-based UUID (v1)
    print("\n2. Time-based UUID (Version 1):")
    print(f"   {UUIDGenerator.generate_v1()}")

    # 3. Generate namespace-based UUIDs (v3 and v5)
    # Python provides standard namespaces like DNS, URL, OID, and X500
    print("\n3. Namespace-based UUIDs (Deterministic):")
    sample_namespace = uuid.NAMESPACE_DNS
    sample_name = "www.example.com"
    
    v3_id = UUIDGenerator.generate_v3(sample_namespace, sample_name)
    v5_id = UUIDGenerator.generate_v5(sample_namespace, sample_name)
    
    print(f"   Namespace: {sample_namespace}")
    print(f"   Name:      {sample_name}")
    print(f"   Version 3 (MD5):  {v3_id}")
    print(f"   Version 5 (SHA1): {v5_id}")

    # 4. Inspect an existing UUID string
    sample_string = "12345678-1234-5678-1234-567812345678"
    UUIDGenerator.inspect_uuid(sample_string)
    
    # Inspect one of our dynamically generated UUIDs
    random_to_inspect = str(UUIDGenerator.generate_v4())
    UUIDGenerator.inspect_uuid(random_to_inspect)
