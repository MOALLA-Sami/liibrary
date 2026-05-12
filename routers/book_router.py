from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_session
from models import BookCreate, BookRead
from services.book_services import *
router = APIRouter(prefix="/books", tags=["Books"])
# CREATE
@router.post("/", response_model=BookRead)
async def create(data: BookCreate, session: AsyncSession =
Depends(get_session)):
    return await create_book(session, data)
# READ ALL
@router.get("/", response_model=list[BookRead])
async def read_all(session: AsyncSession = Depends(get_session)):
    return await get_books(session)
# READ ONE
@router.get("/{book_id}", response_model=BookRead)
async def read_one(book_id: int, session: AsyncSession =
Depends(get_session)):
    book = await get_book(session, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
# UPDATE
@router.put("/{book_id}", response_model=BookRead)
async def update(book_id: int, data: BookCreate, session: AsyncSession =
Depends(get_session)):
    book = await update_book(session, book_id, data)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
# DELETE
@router.delete("/{book_id}")
async def delete(book_id: int, session: AsyncSession = Depends(get_session)):
    result = await delete_book(session, book_id)
    if not result:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Deleted successfully"} 
