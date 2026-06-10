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

TX_HASH = "0xb332647b83e9ed184099ea6cedc5f280f5b49081269680d81c43e9d77088f08c"

result = client.get_transaction(
    TX_HASH
)

print(result)
