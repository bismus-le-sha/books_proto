import grpc
from src.generated import books_pb2
from src.generated import books_pb2_grpc

def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = books_pb2_grpc.BookServiceStub(channel)

        # --- Получение всех книг ---
        print("--- All books ---")
        response = stub.GetAllBooks(books_pb2.GetAllBooksRequest())
        for book_id, book in response.books.items():
            print(f"{book_id}: {book.title} ({book.author}, {book.year})")
            print(f"Description: {book.description}")
            if book.link:
                print(f"Link: {book.link}")
            print()

        # --- Получение одной книги ---
        print("--- Get book with id=1 ---")
        response = stub.GetBook(books_pb2.GetBookRequest(book_id="1"))
        print(f"{response.book.title} by {response.book.author}")

        # --- Создание новой книги ---
        print("--- Create new book ---")
        new_book = books_pb2.Book(
            title="Fahrenheit 451",
            author="Ray Bradbury",
            description="Роман-антиутопия о запрете книг",
            year=1953,
            link="https://en.wikipedia.org/wiki/Fahrenheit_451"
        )
        response = stub.CreateBook(books_pb2.CreateBookRequest(
            book_id="5",
            book=new_book
        ))
        print(f"Created: {response.book.title}")

        # --- Обновление книги ---
        print("--- Update book id=5 ---")
        response = stub.UpdateBook(books_pb2.UpdateBookRequest(
            book_id="5",
            description="Роман-антиутопия о цензуре и сожжении книг"
        ))
        print(f"Updated description: {response.book.description}")

        # --- Удаление книги ---
        print("--- Delete book id=5 ---")
        response = stub.DeleteBook(books_pb2.DeleteBookRequest(book_id="5"))
        print(f"Deleted: {response.book.title}")


if __name__ == "__main__":
    run()
