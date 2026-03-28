import logging
import sys
import time
from datetime import datetime
from colorama import init, Fore, Style

from utils import title_text, read_private_keys_from_list, read_proxy_from_list
from task_sweeper import Sweeper
from settings import ADDRESS
from pathlib import Path


def main():
    start_time = time.time()

    print(Fore.CYAN + title_text)
    print(Fore.YELLOW + "Sweeper только нативных токенов (ETH / xDAI / MNT)")
    print(Fore.CYAN + "───────────────────────────────────────────────")
    print(Style.RESET_ALL)

    keys = read_private_keys_from_list()
    if not keys:
        print(Fore.RED + "Нет приватных ключей в private_keys.txt → выход")
        sys.exit(1)

    print(f"[INFO] Найдено приватных ключей: {len(keys)}")

    proxies = read_proxy_from_list()
    if proxies:
        print(f"[INFO] Найдено прокси: {len(proxies)} (будут использоваться)")
    else:
        print(Fore.YELLOW + "[WARNING] Прокси не найдены → работаем напрямую (медленнее и выше риск бана)")

    print(Fore.CYAN + f"\nЗапуск в {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(Style.RESET_ALL)

    time.sleep(1.5)  

    try:
        sweeper = Sweeper()
        sweeper.sweep_all_wallets()

        elapsed = time.time() - start_time
        print(Fore.GREEN + "\nОбработка завершена успешно.")
        print(f"[SUMMARY] Обработано кошельков: {len(keys)}")
        print(f"[TIME] Время выполнения: {elapsed:.1f} сек")
        print(Fore.CYAN + f"Все средства отправлены на {ADDRESS}")

    except KeyboardInterrupt:
        print(Fore.YELLOW + "\nОстановка по Ctrl+C. Выход.")
        sys.exit(0)

    except Exception as e:
        logger.exception("Критическая ошибка в main:")
        print(Fore.RED + f"Критическая ошибка: {str(e)[:200]}...")
        print("Подробности в logs/main.logs")
        print("Попробуйте перезапустить скрипт или проверить RPC/прокси.")
        sys.exit(1)


init(autoreset=True)
Path('logs').mkdir(parents=True, exist_ok=True)


logging.basicConfig(
    filename='logs/main.logs',
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    filemode='a',
    encoding='utf-8',
    force=True,
)

console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(logging.Formatter('%(asctime)s | %(levelname)s | %(message)s'))
logging.getLogger('').addHandler(console_handler)

logger = logging.getLogger(__name__)

if __name__ == '__main__':
    main()