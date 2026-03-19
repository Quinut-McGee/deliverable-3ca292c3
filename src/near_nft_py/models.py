"""
Data models for NEP compliance.
"""
from pydantic import BaseModel
from typing import Optional

class TokenMetadata(BaseModel):
    title: Optional[str]
    description: Optional[str]
    media: Optional[str]
    media_hash: Optional[str]
    copies: Optional[int]
    issued_at: Optional[str]
    expires_at: Optional[str]
    starts_at: Optional[str]
    updated_at: Optional[str]
    extra: Optional[str]
    reference: Optional[str]
    reference_hash: Optional[str]

class Token(BaseModel):
    token_id: str
    owner_id: str
    metadata: TokenMetadata
    approved_account_ids: Optional[dict]