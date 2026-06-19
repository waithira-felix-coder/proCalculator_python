import ipaddress


class NetworkCalculator:

    @staticmethod
    def subnet_information(network):

        net = ipaddress.ip_network(network, strict=False)

        return {
            "network_address": str(net.network_address),
            "broadcast_address": str(net.broadcast_address),
            "subnet_mask": str(net.netmask),
            "hostmask": str(net.hostmask),
            "total_hosts": net.num_addresses,
            "usable_hosts": max(net.num_addresses - 2, 0)
        }

    @staticmethod
    def ip_to_binary(ip):

        octets = ip.split(".")

        binary_octets = []

        for octet in octets:
            binary_octets.append(
                format(int(octet), "08b")
            )

        return ".".join(binary_octets)