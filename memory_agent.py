memory = {}

def update_memory(ip, attack):
    if ip not in memory:
        memory[ip] = []
    memory[ip].append(attack)

def get_history(ip):
    return memory.get(ip, [])