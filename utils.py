import json
import random
import time
import requests

from pathlib import Path
from typing import List, Optional, Union

from settings import MIN_TIME, MAX_TIME


def read_json(path: Union[str, Path], encoding: str = 'utf-8') -> Union[dict, list]:
    path = Path(path)
    try:
        with path.open('r', encoding=encoding) as f:
            data = json.load(f)
        print(f"[OK] JSON успешно прочитан: {path.name} ({len(data)} элементов)")
        return data
    except FileNotFoundError:
        print(f"[ERROR] Файл не найден: {path}")
        raise
    except json.JSONDecodeError as e:
        print(f"[ERROR] Некорректный JSON в {path}: {e}")
        raise
    except Exception as e:
        print(f"[ERROR] Ошибка при чтении {path}: {e}")
        raise


def check_proxy_alive(proxy_str: str, timeout: int = 7) -> bool:
    proxies = {"http": f"http://{proxy_str}", "https": f"http://{proxy_str}"}
    try:
        r = requests.get("https://api.ipify.org?format=json", proxies=proxies, timeout=timeout)
        if r.status_code == 200:
            ip = r.json().get('ip', 'unknown')
            print(f"[PROXY LIVE] {proxy_str[:50]}... → IP: {ip}")
            return True
        else:
            print(f"[PROXY DEAD] {proxy_str[:50]}... → код {r.status_code}")
            return False
    except Exception as e:
        print(f"[PROXY DEAD] {proxy_str[:50]}... → {str(e)[:70]}")
        return False


def read_private_keys_from_list(path: Union[str, Path] = 'private_keys.txt') -> List[str]:
    path = Path(path)
    if not path.exists():
        print(f"[WARNING] {path} не найден → возвращаем пустой список")
        return []

    try:
        with path.open('r', encoding='utf-8') as f:
            keys = [
                line.strip()
                for line in f
                if line.strip() and not line.strip().startswith('#')
            ]
        print(f"[INFO] Загружено приватных ключей: {len(keys)}")
        return keys
    except Exception as e:
        print(f"[ERROR] Ошибка чтения {path}: {e}")
        return []


def read_proxy_from_list(path: Union[str, Path] = 'proxy.txt') -> List[str]:
    path = Path(path)
    if not path.exists():
        print(f"[WARNING] {path} не найден → работаем без прокси")
        return []

    try:
        with path.open('r', encoding='utf-8') as f:
            proxies = [
                line.strip()
                for line in f
                if line.strip() and not line.strip().startswith('#')
            ]
        print(f"[INFO] Загружено прокси: {len(proxies)}")
        return proxies
    except Exception as e:
        print(f"[ERROR] Ошибка чтения {path}: {e}")
        return []


def my_time_sleep(min_sec: Optional[float] = None, max_sec: Optional[float] = None) -> float:
    min_sec = min_sec if min_sec is not None else MIN_TIME
    max_sec = max_sec if max_sec is not None else MAX_TIME

    if min_sec > max_sec:
        min_sec, max_sec = max_sec, min_sec

    delay = random.uniform(min_sec, max_sec)
    print(f"[DELAY] Пауза {delay:.1f} сек...")
    time.sleep(delay)
    return delay

title_text = '''
# //  $$$$$$$\   $$$$$$\     $$$$$\  $$$$$$\  $$$$$$$\  $$$$$$\ $$\   $$\          $$$$$$\   $$$$$$\  $$$$$$$$\ $$$$$$$$\ 
# //  $$  __$$\ $$  __$$\    \__$$ |$$  __$$\ $$  __$$\ \_$$  _|$$$\  $$ |        $$  __$$\ $$  __$$\ $$  _____|\__$$  __|
# //  $$ |  $$ |$$ /  $$ |      $$ |$$ /  $$ |$$ |  $$ |  $$ |  $$$$\ $$ |        $$ /  \__|$$ /  $$ |$$ |         $$ |   
# //  $$$$$$$\ |$$ |  $$ |      $$ |$$$$$$$$ |$$$$$$$  |  $$ |  $$ $$\$$ |        \$$$$$$\  $$ |  $$ |$$$$$\       $$ |   
# //  $$  __$$\ $$ |  $$ |$$\   $$ |$$  __$$ |$$  __$$<   $$ |  $$ \$$$$ |         \____$$\ $$ |  $$ |$$  __|      $$ |   
# //  $$ |  $$ |$$ |  $$ |$$ |  $$ |$$ |  $$ |$$ |  $$ |  $$ |  $$ |\$$$ |        $$\   $$ |$$ |  $$ |$$ |         $$ |   
# //  $$$$$$$  | $$$$$$  |\$$$$$$  |$$ |  $$ |$$ |  $$ |$$$$$$\ $$ | \$$ |        \$$$$$$  | $$$$$$  |$$ |         $$ |   
# //  \_______/  \______/  \______/ \__|  \__|\__|  \__|\______|\__|  \__|$$$$$$\  \______/  \______/ \__|         \__|   
# //                                                                      \______|                                        
# '''