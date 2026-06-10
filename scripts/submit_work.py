import os

from dotenv import load_dotenv
from eth_account import Account

from genlayer_py import (
    create_client,
    testnet_bradbury
)

load_dotenv()

account = Account.from_key(
    os.getenv("PRIVATE_KEY")
)

client = create_client(
    chain=testnet_bradbury,
    account=account
)

tx_hash = client.write_contract(
    address="0x0e6Bf0231f5C308194D8214C6983686bF33808cA",
    function_name="submit_work",
    args=[
        "demo-job",
        "https://github.com/ritesh/demo5"
    ],
    account=account,
    consensus_max_rotations=1
)

print(tx_hash)
