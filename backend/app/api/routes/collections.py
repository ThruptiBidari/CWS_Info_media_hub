"""
CWS Media & Information Hub
File: collections.py

Saved collections API routes.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import (
    get_db,
    get_current_active_user
)

from app.services.collection_service import CollectionService


router = APIRouter(
    prefix="/collections",
    tags=["Collections"]
)


# --------------------------------------------------
# GET USER COLLECTIONS
# --------------------------------------------------

@router.get("/")
def get_collections(
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = CollectionService(db)

    return service.get_user_collections(
        user=current_user
    )


# --------------------------------------------------
# CREATE COLLECTION
# --------------------------------------------------

@router.post("/")
def create_collection(
    collection_data: dict,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    name = collection_data.get("name")

    if not name or not name.strip():

        raise HTTPException(
            status_code=400,
            detail="Collection name is required."
        )

    service = CollectionService(db)

    return service.create_collection(

        user=current_user,

        name=name,

        description=collection_data.get("description")

    )


# --------------------------------------------------
# GET COLLECTION DETAILS
# --------------------------------------------------

@router.get("/{collection_id}")
def get_collection(
    collection_id: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = CollectionService(db)

    collection = service.get_collection_by_id(

        collection_id=collection_id,

        user=current_user

    )

    if not collection:

        raise HTTPException(
            status_code=404,
            detail="Collection not found."
        )

    return collection


# --------------------------------------------------
# ADD MEDIA TO COLLECTION
# --------------------------------------------------

@router.post("/{collection_id}/media/{media_id}")
def add_media_to_collection(
    collection_id: str,
    media_id: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = CollectionService(db)

    return service.add_media(

        collection_id=collection_id,

        media_id=media_id,

        user=current_user

    )


# --------------------------------------------------
# REMOVE MEDIA FROM COLLECTION
# --------------------------------------------------

@router.delete("/{collection_id}/media/{media_id}")
def remove_media_from_collection(
    collection_id: str,
    media_id: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = CollectionService(db)

    return service.remove_media(

        collection_id=collection_id,

        media_id=media_id,

        user=current_user

    )


# --------------------------------------------------
# DELETE COLLECTION
# --------------------------------------------------

@router.delete("/{collection_id}")
def delete_collection(
    collection_id: str,
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db)
):

    service = CollectionService(db)

    return service.delete_collection(

        collection_id=collection_id,

        user=current_user

    )