import requests
import time
import pandas as pd

PROMETHEUS_URL = "http://media-server:9090"

metrics = {
    "cpu_percent": '''100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[1m])) * 100)''',
    "memory_percent": '''(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100''',
    "network_receive_bytes": '''rate(node_network_receive_bytes_total{device="eth0"}[1m])''',
    "network_transmit_bytes": '''rate(node_network_transmit_bytes_total{device="eth0"}[1m])''',
    "disk_read_bytes": '''rate(node_disk_read_bytes_total{device="sda"}[1m])''',
    "disk_write_bytes": '''rate(node_disk_written_bytes_total{device="sda"}[1m])''',
}

metrics = [cpu_percent, memory_percent, network_receive_bytes, network_transmit_bytes, disk_read_bytes, disk_write_bytes]
d = {}

end = int(time.time())
start = end - 24 * 60 * 60

for metric in metrics:
    res = requests.get(f"${PROMETHEUS_URL}/api/v1/query_range",
                       params = {
                           "query": metric
                       }
                       )