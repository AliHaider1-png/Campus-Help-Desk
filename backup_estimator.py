"""Estimate the space and transfer time for one backup of the lab files."""

from decimal import Decimal, InvalidOperation


def read_file_count():
    while True:
        try:
            count = int(input("Number of files: "))
            if count > 0:
                return count
        except ValueError:
            pass
        print("Enter a positive whole number.")


def read_positive(prompt):
    """Keep the same prompt until the user gives a valid measurement."""
    while True:
        try:
            value = Decimal(input(prompt).strip())
            if value.is_finite() and value > 0:
                return value
        except InvalidOperation:
            pass
        print("Enter a number greater than zero.")


def main():
    print("Lab backup estimator")
    count = read_file_count()
    total_mb = Decimal(0)
    for number in range(1, count + 1):
        total_mb += read_positive(f"Size of file {number} (MB): ")

    storage_gb = read_positive("Available storage (GB): ")
    speed_mbps = read_positive("Transfer speed (Mbps): ")

    # Storage uses 1024 MB per GB. Each byte contains eight bits.
    available_mb = storage_gb * 1024
    seconds = total_mb * 8 / speed_mbps
    print(f"\nTotal size: {total_mb:.2f} MB")
    print(f"Estimated time for one backup: {seconds:.2f} seconds")

    if total_mb <= available_mb:
        print(f"Backup fits. Free space after backup: {available_mb - total_mb:.2f} MB")
    else:
        print(f"Backup does not fit. Extra space needed: {total_mb - available_mb:.2f} MB")

    # Only a full set of all files counts as a usable copy.
    copies = available_mb // total_mb
    print(f"Complete copies that fit: {copies}")
    # If no copy fits, all the original space is still unused.
    unused_mb = available_mb - copies * total_mb
    print(f"Free space after all complete copies: {unused_mb:.2f} MB")


if __name__ == "__main__":
    main()
