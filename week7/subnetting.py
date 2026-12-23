import ipaddress

net = ipaddress.ip_network("192.168.10.0/24")
subnets = list(net.subnets(prefixlen_diff=2))   # 2비트 더 쓰면 4개로 분할

for i, s in enumerate(subnets, 1):
    print(f"{i}번 {s}  첫주소 {s.network_address}  "
          f"브로드캐스트 {s.broadcast_address}  호스트 {s.num_addresses - 2}개")
