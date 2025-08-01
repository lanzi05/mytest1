import requests
from mnemonic import Mnemonic
from eth_account import Account

ETHERSCAN_API_KEY = "MZN3E8DWXAZ9BH37GJF74VJIATENQ6R2IR"  # Replace with your Etherscan API key

def generate_seed_and_check_balance():
    # Generate a 12-word seed phrase
    mnemo = Mnemonic("english")
    words = mnemo.generate(strength=128)
    
    # Derive Ethereum account from seed phrase
    acct = Account.from_mnemonic(words)
    address = acct.address

    # Query Etherscan for ETH balance
    url = f"https://api.etherscan.io/api?module=account&action=balance&address={address}&tag=latest&apikey={ETHERSCAN_API_KEY}"
    resp = requests.get(url)
    if resp.status_code == 200:
        data = resp.json()
        balance_wei = int(data["result"])
        balance_eth = balance_wei / 1e18
    else:
        balance_eth = None

    return {
        "seed_phrase": words,
        "address": address,
        "balance_eth": balance_eth
    }

if __name__ == "__main__":
    result = generate_seed_and_check_balance()
    print("Seed Phrase:", result["seed_phrase"])
    print("Address:", result["address"])
    print("ETH Balance:", result["balance_eth"])
