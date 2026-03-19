"""
Example script demonstrating minting an NFT.
"""
import os
import asyncio
from near_nft_py import NFTClient
from near_nft_py.models import TokenMetadata

# Set the environment variable for the private key
os.environ["NEAR_PRIVATE_KEY"] = "your_private_key_here"

# Set the environment variable for the private key
os.environ["NEAR_PRIVATE_KEY"] = "your_private_key_here"

async def main():
    # Initialize the NFT client
    client = NFTClient(account_id="your_account.testnet", network="testnet")
    
    # Define the metadata for the NFT
    metadata = TokenMetadata(
        title="Artwork",
        description="A beautiful digital artwork",
        media="https://example.com/artwork.jpg",
        copies=1
    )
    
    # Mint the NFT
    try:
        result = await client.mint(
            contract_id="nft.example.testnet",
            token_id="token123",
            metadata=metadata,
            receiver_id="your_account.testnet"
        )
        print("NFT minted successfully!")
        print(f"Transaction result: {result}")
    except Exception as e:
        print(f"Error: {e}")

# Run the async function
if __name__ == "__main__":
    asyncio.run(main())