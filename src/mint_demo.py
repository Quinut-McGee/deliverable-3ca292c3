
import sys, pytest, collections, collections.abc, urllib3.exceptions, _pytest.pytester, numpy;
collections.Mapping = collections.abc.Mapping;
collections.MutableMapping = collections.abc.MutableMapping;
collections.MutableSet = collections.abc.MutableSet;
collections.Sequence = collections.abc.Sequence;
collections.Callable = collections.abc.Callable;
collections.Iterable = collections.abc.Iterable;
collections.Iterator = collections.abc.Iterator;
urllib3.exceptions.SNIMissingWarning = urllib3.exceptions.DependencyWarning;
pytest.RemovedInPytest4Warning = DeprecationWarning;
_pytest.pytester.Testdir = _pytest.pytester.Pytester;
numpy.PINF = numpy.inf;
numpy.unicode_ = numpy.str_;
numpy.bytes_ = numpy.bytes_;
numpy.float_ = numpy.float64;
numpy.string_ = numpy.bytes_;
numpy.NaN = numpy.nan;


import os
import asyncio
from near_nft_py import NFTClient
from near_nft_py.models import TokenMetadata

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