import os
import platform
import shutil
import getpass
import psutil
import time

try:
    while True:
        os.system('clear')
        print("=" * 45)
        print("🖥️  MONITOR DE SEGURANÇA EM TEMPO REAL")
        print("=" * 45)
        print(f"🌐 Sistema: {platform.system()} ({platform.release()})")
        print(f"👤 Usuário: {getpass.getuser()}")
        print("-" * 45)
        
        cpu = psutil.cpu_percent(interval=None)
        memoria = psutil.virtual_memory()
        
        status_cpu = "⚠️ ALTO" if cpu > 80 else "✓ OK"
        status_ram = "⚠️ ALTO" if memoria.percent > 85 else "✓ OK"
        
        print(f"⚙️  Uso de CPU: {cpu}% [{status_cpu}]")
        print(f"🧠  Memória RAM: {memoria.percent}% ({memoria.used // (1024**2)} MB) [{status_ram}]")
        print("-" * 45)
        
        total, used, free = shutil.disk_usage("/")
        print(f"💾 Disco Total: {total // (2**30)} GB")
        print(f"💾 Disco Livre: {free // (2**30)} GB")
        print("=" * 45)
        print("[*] Pressione Ctrl+C para encerrar o monitor.")
        
        time.sleep(3)

except KeyboardInterrupt:
    print("\n[+] Monitor encerrado com sucesso pelo usuário.")
