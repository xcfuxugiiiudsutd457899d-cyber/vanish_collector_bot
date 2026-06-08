import re

def extract_configs(text):
    configs = []
    # VLESS and VMESS patterns
    vless_pattern = r'(vless://[^\s]+)'
    vmess_pattern = r'(vmess://[^\s]+)'
    
    configs.extend(re.findall(vless_pattern, text))
    configs.extend(re.findall(vmess_pattern, text))
    return list(set(configs))  # unique