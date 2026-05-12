from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import Book, BookCreate, book
# CREATE
async def create_book(session: AsyncSession, data: BookCreate):
    book = Book(**data.model_dump())
    session.add(book)
    await session.commit()
    await session.refresh(book)
    return book
# READ ALL
async def get_books(session: AsyncSession):
    result = await session.execute(select(Book))
    return result.scalars().all()
# READ ONE
async def get_book(session: AsyncSession, book_id: int):
    result = await session.execute(
        select(Book).where(Book.id == book_id)
    )
    return result.scalar_one_or_none()
# UPDATE
async def update_book(session: AsyncSession, book_id: int, data: BookCreate):
    book = await get_book(session, book_id)
    if not book:
        return None
 # remplacer toutes les valeurs
    update_data = data.model_dump()
    for key, value in update_data.items():
        setattr(book, key, value)
    await session.commit()
    await session.refresh(book)
    return book
# DELETE
async def delete_book(session: AsyncSession, book_id: int):
    book = await get_book(session, book_id)
    if not book:
        return None
    await session.delete(book)
    await session.commit()
    return True