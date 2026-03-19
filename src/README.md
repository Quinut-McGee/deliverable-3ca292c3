# near-nft-py

Python package for performing full CRUD operations on NEAR Protocol NFTs compliant with NEP standards.

## Installation

```bash
pip install near-nft-py
```

## Usage

### Prerequisites

- Python 3.7+
- NEAR account with private key
- NEAR NFT contract deployed

### Environment Setup

Set your NEAR private key as an environment variable:

```bash
export NEAR_PRIVATE_KEY="your_ed25519_private_key_here"
```

### Basic Example

```python
import os
import asyncio
from near_nft_py import NFTClient
from near_nft_py.models import TokenMetadata

# Set environment variable (or set it in your shell)
os.environ["NEAR_PRIVATE_KEY"] = "your_private_key_here"

async def main():
    # Initialize client
    client = NFTClient(account_id="your_account.testnet", network="testnet")
    
    # Create metadata
    metadata = TokenMetadata(
        title="My NFT",
        description="A unique digital asset",
        media="https://example.com/image.jpg",
        copies=1
    )
    
    # Mint NFT
    result = await client.mint(
        contract_id="nft.example.testnet",
        token_id="token-001",
        metadata=metadata,
        receiver_id="your_account.testnet"
    )
    print(f"Mint result: {result}")

asyncio.run(main())
```

### Available Operations

- **Mint**: Create new NFTs
- **Transfer**: Transfer ownership of NFTs
- **Burn**: Destroy NFTs
- **Get Token**: Retrieve NFT information

## API Reference

### NFTClient

```python
class NFTClient:
    def __init__(self, account_id: str, network: str = "testnet")
    async def mint(contract_id: str, token_id: str, metadata: TokenMetadata, receiver_id: str) -> dict
    async def transfer(contract_id: str, token_id: str, receiver_id: str) -> dict
    async def burn(contract_id: str, token_id: str) -> dict
    async def get_token(contract_id: str, token_id: str) -> Token
```

### Data Models

```python
class TokenMetadata(BaseModel):
    title: Optional[str]
    description: Optional[str]
    media: Optional[str]
    # ... other optional fields

class Token(BaseModel):
    token_id: str
    owner_id: str
    metadata: TokenMetadata
    approved_account_ids: Optional[Dict[str, int]]
```

## Error Handling

Custom exceptions are provided for specific error scenarios:

- `NearNFTError`: Base exception class
- `MintingError`: NFT minting failures
- `TransferError`: NFT transfer failures
- `BurningError`: NFT burning failures

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Building Package

```bash
python setup.py sdist bdist_wheel
```

### Publishing to PyPI

```bash
twine upload dist/*
```

## License

MIT License