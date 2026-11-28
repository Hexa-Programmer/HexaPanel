import psutil

def cpu_percentage():
    return psutil.cpu_percent(interval=1)

def memory_usage():
    memory = psutil.virtual_memory()
    return memory.used / (1024 ** 3)

while True:
    print(f'CPU Usage: {cpu_percentage()}% RAM Usage:{memory_usage():.2f}gb')