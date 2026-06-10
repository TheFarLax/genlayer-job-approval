import os

from dotenv import load_dotenv
from eth_account import Account

from genlayer_py import (
    create_client,
    testnet_bradbury
)

load_dotenv()

private_key = os.getenv("PRIVATE_KEY")

if not private_key:
    raise Exception("PRIVATE_KEY missing in .env")

account = Account.from_key(private_key)

print("Creating client...")

client = create_client(
    chain=testnet_bradbury
)

print("Client created")

print("Address:")
print(account.address)

print()

print("Balance:")
print(
    client.get_balance(
        account.address
    )
)

print()

code = open(
    "contracts/job_approval.py",
    "r"
).read()

print("Contract loaded")
print("Characters:", len(code))

print()
print("Deploying...")

try:
    tx_hash = client.deploy_contract(
        code=code,
        account=account,
        consensus_max_rotations=1
    )

    print()
    print("TX HASH:")
    print(tx_hash)

except Exception as e:
    print()
    print("DEPLOY ERROR")
    print(type(e))
    print(e)
