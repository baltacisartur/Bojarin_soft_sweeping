import time
import random
import logging

from web3 import Web3
from web3.exceptions import (
    TimeExhausted,
    Web3RPCError,
)

from models import NETWORKS
from settings import (
    ADDRESS,
    MIN_BALANCE_TO_SWEEP,
    GAS_BUFFER_WEI,
    GAS_MULTIPLIER,
    RETRY_COUNT,
    MAX_GAS_UNITS,
    MIN_PRIORITY_FEE,
    GAS_BOOST,
)
from utils import my_time_sleep, read_private_keys_from_list, read_proxy_from_list


logger = logging.getLogger(__name__)


class Sweeper:
    def __init__(self):
        self.target_address = Web3.to_checksum_address(ADDRESS)
        print(f"Целевой адрес получателя: {self.target_address}")

    def sweep_all_wallets(self):
        private_keys = read_private_keys_from_list()
        proxies = read_proxy_from_list()

        if not private_keys:
            print("Нет ключей → выход")
            return

        print(f"[START] Обработка {len(private_keys)} кошельков")

        for i, pk in enumerate(private_keys, 1):
            print(f"\n{'═' * 80}")
            print(f"Кошелёк {i} / {len(private_keys)}")

            try:
                account = Web3().eth.account.from_key(pk)
                print(f"Адрес отправителя: {account.address}")
            except Exception as e:
                print(f"Ошибка подписи ключа → пропуск: {e}")
                continue

            proxy = random.choice(proxies) if proxies else None
            proxy_dict = None

            for net in NETWORKS:
                self.process_one_network(pk, proxy_dict, net)

            my_time_sleep()

        print(f"[FINISH] Все кошельки обработаны")

    def process_one_network(self, private_key: str, proxy: dict | None, net):
        print(f"  → {net.name:<12} ", end="", flush=True)

        for attempt in range(1, RETRY_COUNT + 1):
            try:
                rpc_url = random.choice(net.rpcs)
                rpc_short = rpc_url.split('//')[1].split('.')[0].upper()
                print(f"[{rpc_short}] ", end="", flush=True)

                request_kwargs = {"proxies": proxy, "timeout": 35} if proxy else {"timeout": 35}
                w3 = Web3(Web3.HTTPProvider(rpc_url, request_kwargs=request_kwargs))

                if not w3.is_connected():
                    print(f"RPC не отвечает (попытка {attempt})")
                    if attempt == RETRY_COUNT:
                        print("→ пропуск сети")
                        return
                    time.sleep(random.uniform(3, 8))
                    continue

                account = w3.eth.account.from_key(private_key)
                addr = account.address

                balance_wei = w3.eth.get_balance(addr)
                if balance_wei < MIN_BALANCE_TO_SWEEP:
                    print(f"баланс < {MIN_BALANCE_TO_SWEEP / 1e18:.6f} {net.coin_symbol}")
                    return

                balance_eth = balance_wei / 1e18
                print(f"{balance_eth:.6f} {net.coin_symbol} ", end="", flush=True)

                gas_price = int(w3.eth.gas_price * GAS_BOOST)
                priority_fee = MIN_PRIORITY_FEE
                max_fee = gas_price * 2

                try:
                    priority_fee = max(w3.eth.max_priority_fee, MIN_PRIORITY_FEE)
                    base_fee = w3.eth.get_block('latest')['baseFeePerGas']
                    max_fee = base_fee + priority_fee * 3
                except Exception:
                    print("(fee fallback) ", end="", flush=True)

                fallback_gas = {
                    'mantle': 70000000,
                    'zksync': 40000000,
                    'scroll': 35000000,
                    'default': 28000
                }

                try:
                    est_gas = w3.eth.estimate_gas({
                        'from': addr,
                        'to': self.target_address,
                        'value': balance_wei // 2 if balance_wei > 0 else 1,
                    })
                except Exception as e:
                    est_gas = fallback_gas.get(net.name.lower(), fallback_gas['default'])
                    print(f"estimate fail → fallback {est_gas} ", end="", flush=True)

                if net.name.lower() == 'mantle':
                    est_gas = max(est_gas, 65000000)
                else:
                    est_gas = min(est_gas, MAX_GAS_UNITS)

                est_gas = int(est_gas * 1.1)

                print(f"[GAS: {est_gas}] ", end="", flush=True)

                gas_cost_wei = int(max_fee * est_gas) + GAS_BUFFER_WEI

                min_reserve = Web3.to_wei(0.00005, 'ether')
                if balance_wei <= gas_cost_wei + min_reserve:
                    print(f"недостаточно газа")
                    return

                amount_wei = balance_wei - gas_cost_wei

                tx = {
                    'nonce': w3.eth.get_transaction_count(addr, 'pending'),
                    'to': self.target_address,
                    'value': amount_wei,
                    'gas': est_gas,
                    'chainId': net.chain_id,
                }

                if net.eip1559_tx:
                    tx['maxFeePerGas'] = max_fee
                    tx['maxPriorityFeePerGas'] = priority_fee
                else:
                    tx['gasPrice'] = gas_price

                signed_tx = w3.eth.account.sign_transaction(tx, private_key)

                tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
                tx_hash_str = tx_hash.hex()
                print(f"→ tx {tx_hash_str[:10]}... ", end="", flush=True)

                try:
                    receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=60)
                except TimeExhausted:
                    print("таймаут")
                    return

                if receipt.status == 1:
                    print(f"УСПЕХ → {net.explorer}tx/{tx_hash_str}")
                    logger.info(f"[{net.name}] SUCCESS: {tx_hash_str}")
                else:
                    print("REVERT")

                time.sleep(random.uniform(1.2, 4.0))
                return

            except Web3RPCError as rpc_err:
                print(f"RPC ошибка → retry")
                if attempt == RETRY_COUNT:
                    return
                time.sleep(random.uniform(3, 10))

            except Exception as e:
                print(f"ошибка → retry: {str(e)[:80]}")
                if attempt == RETRY_COUNT:
                    return
                time.sleep(random.uniform(2, 8))




