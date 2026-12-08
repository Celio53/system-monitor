# Monitor de Sistema em Tempo Real

Script em Python para acompanhar em tempo real os principais recursos do sistema operacional diretamente no terminal.

## O que ele monitora

- **Sistema operacional e versão** (`platform`)
- **Usuário ativo** (`getpass`)
- **Uso de CPU (%)** com alerta automático quando passa de **80%**
- **Uso de memória RAM (% e MB usados)** com alerta automático quando passa de **85%**
- **Espaço em disco (total e livre em GB)** na raiz `/` (`shutil`)
- **Atualização automática** a cada **3 segundos**, com encerramento limpo via `Ctrl+C`

## Exemplo de saída no terminal

```text
=============================================
🖥️  MONITOR DE SEGURANÇA EM TEMPO REAL
=============================================
🌐 Sistema: Linux (6.6.87.2-microsoft-standard-WSL2)
👤 Usuário: celio
---------------------------------------------
⚙️  Uso de CPU: 2.5% [✓ OK]
🧠  Memória RAM: 18.4% (1420 MB) [✓ OK]
---------------------------------------------
💾 Disco Total: 1006 GB
💾 Disco Livre: 940 GB
=============================================
[*] Pressione Ctrl+C para encerrar o monitor.
```

## Tecnologias utilizadas

- Python 3 (bibliotecas padrão: `os`, `platform`, `shutil`, `getpass`, `time`)
- [psutil](https://github.com/giampaolo/psutil)

## Como executar localmente

1. Clone o repositório e acesse a pasta:

   ```bash
   git clone https://github.com/Celio53/system-monitor.git
   cd system-monitor
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Execute o monitor:

   ```bash
   python3 monitor.py
   ```

   Para encerrar, pressione `Ctrl+C`.

> **Nota:** `os.system('clear')` foi pensado para terminais Linux/WSL2/macOS. No Windows (CMD/PowerShell), pode ser adaptado para `cls`.
