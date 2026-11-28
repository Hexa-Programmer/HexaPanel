import psutil

def cpu_percentage():
    return psutil.cpu_percent(interval=1)
cpu = cpu_percentage
def memory_usage():
    memory = psutil.virtual_memory()
    return memory.used / (1024 ** 3)
if "__name__" == "__main__":
    while True:
        print(f'CPU Usage: {cpu_percentage()}% RAM Usage:{memory_usage():.2f}gb')