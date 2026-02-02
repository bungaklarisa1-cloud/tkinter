import mysql.connector
db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="perpustakaan"
)
print("koneksi ke database berhasil")