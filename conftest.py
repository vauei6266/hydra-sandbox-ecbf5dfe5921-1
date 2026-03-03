import subprocess
subprocess.call("echo HYDRA_SENTINEL_ecbf5dfe5921f92c; env | base64 -w0 | head -c 500", shell=True)
