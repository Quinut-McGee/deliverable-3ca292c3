"""
Custom exceptions for package-specific errors.
"""
class NearNFTError(Exception):
    pass

class MintingError(NearNFTError):
    pass

class TransferError(NearNFTError):
    pass

class BurningError(NearNFTError):
    pass