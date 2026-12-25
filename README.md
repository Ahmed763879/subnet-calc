# IPv4 subnet calculator

A small Python script I wrote while learning subnetting. You give it an IP address and a prefix length, and it prints the network address, the broadcast address, the first and last usable host, the subnet mask, the wildcard mask, and how many usable hosts the subnet has.

One file, standard library only, nothing to install.

## How to run

You need Python 3. Then:

```
python3 subnet_calc.py
```

It asks for the IP address and the prefix length, and prints the results.

## Example run

```
$ python3 subnet_calc.py
IPv4 subnet calculator

IP address (for example 192.168.1.10): 192.168.1.10
Prefix length (0-32, for example 24): 24

Address you gave me: 192.168.1.10
Network address:     192.168.1.0
Broadcast address:   192.168.1.255
First usable host:   192.168.1.1
Last usable host:    192.168.1.254
Subnet mask:         255.255.255.0
Wildcard mask:       0.0.0.255
Usable hosts:        254
```

Bad input does not crash it. If the address is not a valid IPv4 address, or the prefix is not a number between 0 and 32, it says what is wrong and asks again.

`/31` and `/32` are handled as the special cases they are. A `/31` has no broadcast address and both of its addresses are usable. A `/32` is a single address.

## What I learned

- The prefix length and the subnet mask are the same information written two ways. A `/24` is 24 ones followed by eight zeros, which is `255.255.255.0`.
- The first address in a block is the network address and the last one is the broadcast address, so a normal subnet has two fewer usable addresses than it has addresses.
- `/31` and `/32` break that rule, and it took me a while to see why.
- Checking input before using it is the difference between a script that works and one that dies on a typo.
- Python's `ipaddress` module does the math for me. I used it, but I worked a few subnets out by hand first, so I could tell when the script was wrong.
