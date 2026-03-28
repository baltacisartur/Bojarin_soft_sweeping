from decimal import Decimal
from typing import Union
import random


class TokenAmount:
    def __init__(self, amount: Union[int, float, str, Decimal], decimals: int = 18, wei: bool = False):
        self.decimals = decimals

        if wei:
            self.wei: int = int(amount)
            self.ether: Decimal = Decimal(str(amount)) / Decimal(10 ** decimals)
        else:
            self.ether: Decimal = Decimal(str(amount))
            self.wei: int = int(self.ether * Decimal(10 ** decimals))
        
    def __repr__(self):
        return f'<TokenAmount ether={self.ether} wei={self.wei}>'
    

class Network:
    def __init__(self,
                 name: str,
                 rpcs: list[str],       
                 chain_id: int,
                 eip1559_tx: bool,
                 coin_symbol: str,
                 explorer: str,
                 decimals: int = 18,
                 ):
        self.name = name
        self.rpcs = rpcs                
        self.chain_id = chain_id
        self.eip1559_tx = eip1559_tx
        self.coin_symbol = coin_symbol
        self.explorer = explorer
        self.decimals = decimals

    def __str__(self):
        return f'{self.name}'
    

Ethereum = Network(
    name='ethereum',
    rpcs=[
        "https://eth.llamarpc.com",
        "https://ethereum-rpc.publicnode.com",
        "https://1rpc.io/eth",
    ],
    chain_id=1,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://etherscan.io/',
)

Arbitrum = Network(
    name='arbitrum',
    rpcs=[
        "https://arbitrum-one.publicnode.com",
        "https://rpc.ankr.com/arbitrum",
        "https://arbitrum.drpc.org",
    ],
    chain_id=42161,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://arbiscan.io/',
)

Optimism = Network(
    name='optimism',
    rpcs=[
        "https://1rpc.io/op",
        "https://mainnet.optimism.io",
        "https://optimism-rpc.publicnode.com",
    ],
    chain_id=10,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://optimistic.etherscan.io/',
)

Base = Network(
    name='base',
    rpcs=[
        "https://base.llamarpc.com",
        "https://base.drpc.org",
        "https://1rpc.io/base",
    ],
    chain_id=8453,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://basescan.org/',
)

ZkSync = Network(
    name='zksync',
    rpcs=[
        "https://mainnet.era.zksync.io",        
        "https://zksync.drpc.org",  
        "https://zksync-era.api.pocket.network",
    ],
    chain_id=324,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://explorer.zksync.io/',
)

Linea = Network(
    name='linea',
    rpcs=[
        "https://linea-mainnet.publicnode.com",
        "https://linea.drpc.org",
        "https://rpc.linea.build",
    ],
    chain_id=59144,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://lineascan.build/',
)

Scroll = Network(
    name='scroll',
    rpcs=[
        "https://scroll-mainnet.publicnode.com",
        "https://rpc.scroll.io",
        "https://scroll.drpc.org",
        "https://scroll.api.onfinality.io/public",
        "https://scroll.api.pocket.network",
    ],
    chain_id=534352,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://scrollscan.com/',
)

Zora = Network(
    name='zora',
    rpcs=[
        "https://rpc.zora.energy",
        "https://zora.drpc.org",
        "https://rpc.zora.co/http",
    ],
    chain_id=7777777,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://explorer.zora.energy/',
)

Taiko = Network(
    name='taiko',
    rpcs=[
        "https://rpc.mainnet.taiko.xyz",
        "https://taiko-mainnet.publicnode.com",
        "https://taiko.drpc.org",
        "https://rpc.ankr.com/taiko",
        "https://taiko-json-rpc.stakely.io",
    ],
    chain_id=167000,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://taikoscan.io/',
)

Gnosis = Network(
    name='gnosis',
    rpcs=[
        "https://rpc.gnosischain.com",
        "https://gnosis.api.pocket.network",
        "https://gnosis.drpc.org",
    ],
    chain_id=100,
    eip1559_tx=True,
    coin_symbol='xDAI',
    explorer='https://gnosisscan.io/',
)

Mantle = Network(
    name='mantle',
    rpcs=[
        "https://mantle-rpc.publicnode.com",
        "https://rpc.mantle.xyz",
        "https://1rpc.io/mantle",
    ],
    chain_id=5000,
    eip1559_tx=True,
    coin_symbol='MNT',
    explorer='https://explorer.mantle.xyz/',
)

Mode = Network(
    name='mode',
    rpcs=[
        "https://1rpc.io/mode",
        "https://mode.drpc.org",
        "https://mainnet.mode.network",
    ],
    chain_id=34443,
    eip1559_tx=True,
    coin_symbol='ETH',
    explorer='https://explorer.mode.network/',
)

NETWORKS = [
    Ethereum,
    Arbitrum,
    Optimism,
    Base,
    ZkSync,
    Linea,
    Scroll,
    Mode,
    Zora,
    Taiko,
    Gnosis,
    Mantle,
]
