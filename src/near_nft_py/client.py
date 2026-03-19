"""
Main NFT client class for NEAR Protocol NFT operations.
"""
import os
import httpx
from near_api.account import Account
from near_api import keypair, signer
from .models import TokenMetadata, Token
from .exceptions import NearNFTError, MintingError, TransferError, BurningError

class NFTClient:
    def __init__(self, account_id: str, network: str = "testnet"):
        self.account_id = account_id
        self.network = network
        self.rpc_url = f"https://rpc.{network}.near.org"
        
        # Initialize keypair from private key
        private_key = os.environ.get("NEAR_PRIVATE_KEY")
        if not private_key:
            raise ValueError("NEAR_PRIVATE_KEY environment variable is required")
        
        self.kp = keypair.KeyPair(secret_key=private_key)
        self.signer = signer.Signer(account_id, self.kp)
        
        # Initialize account
        self.account = Account(self.rpc_url, self.signer, account_id)
    
    async def mint(self, contract_id: str, token_id: str, metadata: TokenMetadata, receiver_id: str) -> dict:
        try:
            # Call the mint function on the contract
            result = await self.account.call_function(
                contract_id=contract_id,
                method_name="nft_mint",
                args={
                    "token_id": token_id,
                    "metadata": metadata.dict(),
                    "receiver_id": receiver_id
                }
            )
            return result
        except Exception as e:
            raise MintingError(f"Failed to mint NFT: {str(e)}") from e
    
    async def transfer(self, contract_id: str, token_id: str, receiver_id: str) -> dict:
        try:
            # Call the transfer function on the contract
            result = await self.account.call_function(
                contract_id=contract_id,
                method_name="nft_transfer",
                args={
                    "token_id": token_id,
                    "receiver_id": receiver_id
                }
            )
            return result
        except Exception as e:
            raise TransferError(f"Failed to transfer NFT: {str(e)}") from e
    
    async def burn(self, contract_id: str, token_id: str) -> dict:
        try:
            # Call the burn function on the contract
            result = await self.account.call_function(
                contract_id=contract_id,
                method_name="nft_burn",
                args={"token_id": token_id}
            )
            return result
        except Exception as e:
            raise BurningError(f"Failed to burn NFT: {str(e)}") from e
    
    async def get_token(self, contract_id: str, token_id: str) -> Token:
        try:
            # Call the nft_token function on the contract
            result = await self.account.call_function(
                contract_id=contract_id,
                method_name="nft_token",
                args={"token_id": token_id}
            )
            # Parse the result into a Token object
            return Token(**result)
        except Exception as e:
            raise NearNFTError(f"Failed to get token: {str(e)}") from e