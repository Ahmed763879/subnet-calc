"""IPv4 subnet calculator.

Give it an IP address and a prefix length, and it prints the details of the
network that address belongs to.
"""

import ipaddress


def read_address():
    """Keep asking until the user types an IPv4 address we can use."""
    while True:
        text = input("IP address (for example 192.168.1.10): ").strip()
        try:
            return ipaddress.IPv4Address(text)
        except ValueError:
            print("That is not a valid IPv4 address. Try something like 192.168.1.10.")


def read_prefix():
    """Keep asking until the user types a prefix between 0 and 32."""
    while True:
        text = input("Prefix length (0-32, for example 24): ").strip()
        if not text.isdigit():
            print("The prefix has to be a whole number between 0 and 32.")
            continue
        prefix = int(text)
        if prefix > 32:
            print("The prefix has to be between 0 and 32.")
            continue
        return prefix


def main():
    print("IPv4 subnet calculator")
    print()

    address = read_address()
    prefix = read_prefix()
    network = ipaddress.IPv4Network(str(address) + "/" + str(prefix), strict=False)

    # The first address in a block is the network address and the last one is
    # the broadcast address, so normal subnets lose both of them.
    if prefix <= 30:
        first_host = network.network_address + 1
        last_host = network.broadcast_address - 1
        usable_hosts = network.num_addresses - 2
    elif prefix == 31:
        # A /31 is used for point to point links. Both addresses are usable.
        first_host = network.network_address
        last_host = network.broadcast_address
        usable_hosts = 2
    else:
        # A /32 is one single address.
        first_host = network.network_address
        last_host = network.network_address
        usable_hosts = 1

    print()
    print("Address you gave me:", address)
    print("Network address:    ", network.network_address)
    print("Broadcast address:  ", network.broadcast_address)
    print("First usable host:  ", first_host)
    print("Last usable host:   ", last_host)
    print("Subnet mask:        ", network.netmask)
    print("Wildcard mask:      ", network.hostmask)
    print("Usable hosts:       ", usable_hosts)

    if prefix == 31:
        print()
        print("A /31 has no broadcast address. It is normally used between two routers.")
    if prefix == 32:
        print()
        print("A /32 is a single address, so there is no network or broadcast address.")


if __name__ == "__main__":
    main()
