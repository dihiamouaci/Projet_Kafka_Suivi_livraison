import subprocess
import sys

commands = [
    [sys.executable, "-m", "src.kafka_app.consumer"],
    [sys.executable, "-m", "src.kafka_app.producer"],
]

processes = []
try:
    for cmd in commands:
        processes.append(subprocess.Popen(cmd))
    for process in processes:
        process.wait()
except KeyboardInterrupt:
    for process in processes:
        process.terminate()
