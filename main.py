from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import Optional, List
import models
import schemas
from database import get_db

app = FastAPI(title="HOA Accounts API", version="1.0.0")

@app.get("/")
def root():
    return {"message": "HOA Accounts API", "version": "1.0.0"}

@app.get("/admin/search", response_model=List[schemas.HOAAccountAdmin])
def search_admin(
    account: Optional[str] = Query(None, description="Search by account"),
    address: Optional[str] = Query(None, description="Search by address"),
    mailing_address: Optional[str] = Query(None, description="Search by mailing address"),
    owner_name: Optional[str] = Query(None, description="Search by owner name"),
    db: Session = Depends(get_db)
):
    """Search hoa_accounts_admin view by any field"""
    query = db.query(models.HOAAccountAdmin)
    
    filters = []
    if account:
        filters.append(models.HOAAccountAdmin.account.ilike(f"%{account}%"))
    if address:
        filters.append(models.HOAAccountAdmin.address.ilike(f"%{address}%"))
    if mailing_address:
        filters.append(models.HOAAccountAdmin.mailing_address.ilike(f"%{mailing_address}%"))
    if owner_name:
        filters.append(models.HOAAccountAdmin.owner_name.ilike(f"%{owner_name}%"))
    
    if filters:
        query = query.filter(or_(*filters))
    
    results = query.all()
    return results

@app.get("/member/search", response_model=List[schemas.HOAAccountMember])
def search_member(
    account: Optional[str] = Query(None, description="Search by account"),
    address: Optional[str] = Query(None, description="Search by address"),
    mailing_address: Optional[str] = Query(None, description="Search by mailing address"),
    owner_name: Optional[str] = Query(None, description="Search by owner name"),
    db: Session = Depends(get_db)
):
    """Search hoa_accounts_mbr view by any field"""
    query = db.query(models.HOAAccountMember)
    
    filters = []
    if account:
        filters.append(models.HOAAccountMember.account.ilike(f"%{account}%"))
    if address:
        filters.append(models.HOAAccountMember.address.ilike(f"%{address}%"))
    if mailing_address:
        filters.append(models.HOAAccountMember.mailing_address.ilike(f"%{mailing_address}%"))
    if owner_name:
        filters.append(models.HOAAccountMember.owner_name.ilike(f"%{owner_name}%"))
    
    if filters:
        query = query.filter(or_(*filters))
    
    results = query.all()
    return results

@app.get("/admin/all", response_model=List[schemas.HOAAccountAdmin])
def get_all_admin(db: Session = Depends(get_db)):
    """Get all records from hoa_accounts_admin view"""
    return db.query(models.HOAAccountAdmin).all()

@app.get("/member/all", response_model=List[schemas.HOAAccountMember])
def get_all_member(db: Session = Depends(get_db)):
    """Get all records from hoa_accounts_mbr view"""
    return db.query(models.HOAAccountMember).all()
