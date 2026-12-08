import psutil
import cpuinfo
import socket  

def cpu_percentage():
    return psutil.cpu_percent(interval=1)
cpu = cpu_percentage

def memory_percentage():
    memory = psutil.virtual_memory()
    return memory.percent

def memory_available():
    memory = psutil.virtual_memory()
    return memory.total / (1024**3)

def memory_used():
    memory = psutil.virtual_memory()
    return memory.used / (1024**3)

def processor():
    info = cpuinfo.get_cpu_info()
    return info.get('brand_raw', 'Unknown Processor')

def host_model():
    return socket.gethostname()

def disk_percentage(path="/"):
    return psutil.disk_usage(path).percent

def disk_total(path="/"):
    return psutil.disk_usage(path).total / (1024**3)

def disk_used(path="/"):
    return psutil.disk_usage(path).used / (1024**3)

def disk_free(path="/"):
    return psutil.disk_usage(path).free / (1024**3)