from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """ifJ0IJMDvyJyC7HLWIY-jxa4rx4x33172aKdrYPCtTc="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_businesses(request: Request, db: Session):

    query = db.query(models.Businesses)

    businesses_all = query.all()
    businesses_all = (
        [new_data.to_dict() for new_data in businesses_all]
        if businesses_all
        else businesses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"businesses_all": businesses_all},
    }
    return res


async def get_businesses_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Businesses)
    query = query.filter(and_(models.Businesses.id == id))

    businesses_one = query.first()

    businesses_one = (
        (
            businesses_one.to_dict()
            if hasattr(businesses_one, "to_dict")
            else vars(businesses_one)
        )
        if businesses_one
        else businesses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"businesses_one": businesses_one},
    }
    return res


async def get_parties(request: Request, db: Session):

    query = db.query(models.Parties)

    parties_all = query.all()
    parties_all = (
        [new_data.to_dict() for new_data in parties_all] if parties_all else parties_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parties_all": parties_all},
    }
    return res


async def get_parties_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Parties)
    query = query.filter(and_(models.Parties.id == id))

    parties_one = query.first()

    parties_one = (
        (
            parties_one.to_dict()
            if hasattr(parties_one, "to_dict")
            else vars(parties_one)
        )
        if parties_one
        else parties_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parties_one": parties_one},
    }
    return res


async def post_parties(
    request: Request,
    db: Session,
    raw_data: schemas.PostParties,
):
    business_id: Union[int, float] = raw_data.business_id
    name: str = raw_data.name
    phone_number: str = raw_data.phone_number
    party_type: str = raw_data.party_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "party_type": party_type,
        "business_id": business_id,
        "phone_number": phone_number,
        "created_at_dt": created_at_dt,
    }
    new_parties = models.Parties(**record_to_be_added)
    db.add(new_parties)
    db.commit()
    db.refresh(new_parties)
    parties_inserted_record = new_parties.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parties_inserted_record": parties_inserted_record},
    }
    return res


async def put_parties_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPartiesId,
):
    id: Union[int, float] = raw_data.id
    business_id: Union[int, float] = raw_data.business_id
    name: str = raw_data.name
    phone_number: str = raw_data.phone_number
    party_type: str = raw_data.party_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Parties)
    query = query.filter(and_(models.Parties.id == id))
    parties_edited_record = query.first()

    if parties_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "party_type": party_type,
            "business_id": business_id,
            "phone_number": phone_number,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(parties_edited_record, key, value)

        db.commit()

        db.refresh(parties_edited_record)

        parties_edited_record = (
            parties_edited_record.to_dict()
            if hasattr(parties_edited_record, "to_dict")
            else vars(parties_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parties_edited_record": parties_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """ifJ0IJMDvyJyC7HLWIY-jxa4rx4x33172aKdrYPCtTc="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_businesses(
    request: Request,
    db: Session,
    raw_data: schemas.PostBusinesses,
):
    user_id: Union[int, float] = raw_data.user_id
    business_name: str = raw_data.business_name
    phone_number: str = raw_data.phone_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "phone_number": phone_number,
        "business_name": business_name,
        "created_at_dt": created_at_dt,
    }
    new_businesses = models.Businesses(**record_to_be_added)
    db.add(new_businesses)
    db.commit()
    db.refresh(new_businesses)
    businesses_inserted_record = new_businesses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"businesses_inserted_record": businesses_inserted_record},
    }
    return res


async def put_businesses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBusinessesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    business_name: str = raw_data.business_name
    phone_number: str = raw_data.phone_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Businesses)
    query = query.filter(and_(models.Businesses.id == id))
    businesses_edited_record = query.first()

    if businesses_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "phone_number": phone_number,
            "business_name": business_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(businesses_edited_record, key, value)

        db.commit()

        db.refresh(businesses_edited_record)

        businesses_edited_record = (
            businesses_edited_record.to_dict()
            if hasattr(businesses_edited_record, "to_dict")
            else vars(businesses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"businesses_edited_record": businesses_edited_record},
    }
    return res


async def delete_businesses_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Businesses)
    query = query.filter(and_(models.Businesses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        businesses_deleted = record_to_delete.to_dict()
    else:
        businesses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"businesses_deleted": businesses_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzaGl2YW0uc3JpdmFzdGF2YSsyQG5vdm9zdGFjay5jb20iLCAidXNlcl9pZCI6ICJhOTY5ZWFlNmE3NGU0NzIzYjEwYzg5ODMwM2U2MGY4YyIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJhOTY5ZWFlNmE3NGU0NzIzYjEwYzg5ODMwM2U2MGY4YyIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3NjI3NTY3MSwgImV4cGlyeV90aW1lIjogMTc3NjI3NTY3MX0YSw6B5OVR_5jr1PI3wYu1-k_PD_IxlkCc4bGJT3PgGcTHcdmVipGjNG237l1zqIf75e4TaxaPrGQ1Y9cOXE4L",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_2934e8b9e1d445a0bf6d923f166e9f59",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_parties_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Parties)
    query = query.filter(and_(models.Parties.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parties_deleted = record_to_delete.to_dict()
    else:
        parties_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parties_deleted": parties_deleted},
    }
    return res


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    party_id: Union[int, float] = raw_data.party_id
    entry_type: str = raw_data.entry_type
    amount: float = raw_data.amount
    transaction_date_dt: str = convert_to_datetime(raw_data.transaction_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "party_id": party_id,
        "entry_type": entry_type,
        "created_at_dt": created_at_dt,
        "transaction_date_dt": transaction_date_dt,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    party_id: Union[int, float] = raw_data.party_id
    entry_type: str = raw_data.entry_type
    amount: float = raw_data.amount
    transaction_date_dt: str = convert_to_datetime(raw_data.transaction_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "party_id": party_id,
            "entry_type": entry_type,
            "created_at_dt": created_at_dt,
            "transaction_date_dt": transaction_date_dt,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """ifJ0IJMDvyJyC7HLWIY-jxa4rx4x33172aKdrYPCtTc=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": user_profile},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
