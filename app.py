import logging
import os

from dotenv import load_dotenv
from flask import Flask, request
from sqlalchemy import create_engine, select
from sqlalchemy.exc import IntegrityError, OperationalError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

load_dotenv()
logging.basicConfig(level=logging.INFO)
logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)
engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///library.db"))


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    year: Mapped[int | None]

    def to_dict(self):
        return {"id": self.id, "title": self.title, "year": self.year}


Base.metadata.create_all(engine)
app = Flask(__name__)


@app.route("/books")
def all_books():
    app.logger.info("Books requested")
    with Session(engine) as session:
        books = session.scalars(select(Book).order_by(Book.id)).all()
        return [book.to_dict() for book in books]


@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()
    with Session(engine) as session:
        book = Book(title=data.get("title"), year=data.get("year"))
        try:
            session.add(book)
            session.commit()
        except IntegrityError:
            session.rollback()
            return {"error": "The database rejected the book"}, 400
        app.logger.info("Book added: %s", book.title)
        return book.to_dict(), 201


@app.route("/health")
def health():
    try:
        with Session(engine) as session:
            session.execute(select(1))
    except OperationalError:
        return {"status": "unavailable"}, 503
    return {"status": "ok"}
