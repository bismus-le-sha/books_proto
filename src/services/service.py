from concurrent import futures
import logging
import grpc

from src.generated import books_pb2
from src.generated import books_pb2_grpc

class BookService(books_pb2_grpc.BookServiceServicer):
    def __init__(self):
        self.data = {
            "1": books_pb2.Book(
                title="1984",
                author="George Orwell",
                description="Дистопия о тоталитарном государстве",
                year=1949,
                link="https://en.wikipedia.org/wiki/Nineteen_Eighty-Four"
            ),
            "2": books_pb2.Book(
                title="Brave New World",
                author="Aldous Huxley",
                description="Антиутопия о будущем технологически развитого общества",
                year=1932,
                link="https://en.wikipedia.org/wiki/Brave_New_World"
            ),
        }

    def GetAllBooks(self, request, context):
        return books_pb2.GetAllBooksResponse(books=self.data)

    def GetBook(self, request, context):
        book_id = request.book_id
        if book_id not in self.data:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"Book '{book_id}' not found")
            return books_pb2.BookResponse()
        return books_pb2.BookResponse(book=self.data[book_id])

    def CreateBook(self, request, context):
        book_id = request.book_id
        if book_id in self.data:
            context.set_code(grpc.StatusCode.ALREADY_EXISTS)
            context.set_details(f"Book '{book_id}' already exists")
            return books_pb2.BookResponse()
        self.data[book_id] = request.book
        return books_pb2.BookResponse(book=request.book)

    def UpdateBook(self, request, context):
        book_id = request.book_id
        if book_id not in self.data:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"Book '{book_id}' not found")
            return books_pb2.BookResponse()

        book = self.data[book_id]

        if request.HasField("title"):
            book.title = request.title
        if request.HasField("author"):
            book.author = request.author
        if request.HasField("description"):
            book.description = request.description
        if request.HasField("year"):
            book.year = request.year
        if request.HasField("link"):
            book.link = request.link

        self.data[book_id] = book
        return books_pb2.BookResponse(book=book)

    def DeleteBook(self, request, context):
        book_id = request.book_id
        if book_id not in self.data:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"Book '{book_id}' not found")
            return books_pb2.BookResponse()
        deleted = self.data.pop(book_id)
        return books_pb2.BookResponse(book=deleted)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    books_pb2_grpc.add_BookServiceServicer_to_server(BookService(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("BookService server started on port 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    logging.basicConfig()
    serve()
