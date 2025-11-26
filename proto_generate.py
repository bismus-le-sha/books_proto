#!/usr/bin/env python3
import subprocess
import sys

# Генерация Python-кода из protobuf
subprocess.run([
    sys.executable, "-m", "grpc_tools.protoc",
    "-Iproto",
    "--python_out=src/generated",
    "--grpc_python_out=src/generated",
    "proto/books.proto"
])

# Исправление импортов
grpc_file = "src/generated/books_pb2_grpc.py"

with open(grpc_file, 'r') as f:
    content = f.read()

content = content.replace(
    'import books_pb2 as books__pb2',
    'from . import books_pb2 as books__pb2'
)

with open(grpc_file, 'w') as f:
    f.write(content)
