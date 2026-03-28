from web3 import Web3


ADDRESS = ''

MIN_TIME = 5 # мин задержка между кошельками (сек)
MAX_TIME = 15 # макс задержка между кошельками (сек)
MIN_BALANCE_TO_SWEEP = Web3.to_wei(0.0001, 'ether')  
GAS_BUFFER_WEI = Web3.to_wei(0.00015, 'ether')         
GAS_MULTIPLIER = 1.45
RETRY_COUNT = 3
MAX_GAS_UNITS = 60000           
MIN_PRIORITY_FEE = Web3.to_wei(0.1, 'gwei')
GAS_BOOST = 1.12                
