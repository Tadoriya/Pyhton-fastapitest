from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
from auth import get_current_user
from models import User
from schemas import UserUpdate, UserResponse
from database import get_db

router = APIRouter()


@router.get("/", response_model=List[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)   # 🔒 protégé
):
    """Récupère la liste de tous les utilisateurs. (auth requise)"""
    return crud.get_users(db, skip=skip, limit=limit)


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    """Retourne le profil de l'utilisateur connecté."""
    return current_user


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)   # 🔒 protégé
):
    """Récupère un utilisateur par son ID. (auth requise)"""
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")
    return user


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)   # 🔒 protégé
):
    """Met à jour partiellement un utilisateur. (auth requise)"""
    updated = crud.update_user(db, user_id, user_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")
    return updated


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)   # 🔒 protégé
):
    """Supprime un utilisateur. (auth requise)"""
    deleted = crud.delete_user(db, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")
