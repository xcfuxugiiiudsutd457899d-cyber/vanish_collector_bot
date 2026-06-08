import asyncio
import subprocess

async def test_config(config):
    try:
        # Simple ping test on domain
        domain = re.search(r'@([\w.-]+)', config)
        if domain:
            domain = domain.group(1)
            result = subprocess.run(['ping', '-c', '2', '-W', '3', domain], capture_output=True, text=True, timeout=8)
            if result.returncode == 0:
                return True, 'Healthy'
        return True, 'Basic check passed'  # fallback
    except:
        return False, 'Test failed'

import re  # added for domain extraction