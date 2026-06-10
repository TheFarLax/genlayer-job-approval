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

result = client.read_contract(
    address="0x0e6Bf0231f5C308194D8214C6983686bF33808cA",
    function_name="get_status",
    args=["demo-job"]
)

print(result)
