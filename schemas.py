from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Businesses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    business_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBusinesses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    business_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Parties(BaseModel):
    business_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    party_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadParties(BaseModel):
    business_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    party_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    party_id: Optional[Union[int, float]]=None
    entry_type: Optional[str]=None
    amount: Optional[float]=None
    transaction_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    party_id: Optional[Union[int, float]]=None
    entry_type: Optional[str]=None
    amount: Optional[float]=None
    transaction_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostParties(BaseModel):
    business_id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    party_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPartiesId(BaseModel):
    id: Union[int, float] = Field(...)
    business_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    party_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBusinesses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    business_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBusinessesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    business_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    party_id: Optional[Union[int, float]]=None
    entry_type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    party_id: Optional[Union[int, float]]=None
    entry_type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBusinessesIdQueryParams(BaseModel):
    """Query parameter validation for get_businesses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPartiesIdQueryParams(BaseModel):
    """Query parameter validation for get_parties_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBusinessesIdQueryParams(BaseModel):
    """Query parameter validation for delete_businesses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePartiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_parties_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
