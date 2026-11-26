# Equipment Loans Serverless API (AWS Track C)

Implementasi arsitektur cloud serverless untuk sistem peminjaman alat laboratorium menggunakan AWS Lambda, Lambda Function URL, dan Amazon S3 sebagai object storage.

## Architecture
* **Public Endpoint:** AWS Lambda Function URL (HTTPS endpoint publik dengan konfigurasi CORS aktif).
* **Compute Layer:** AWS Lambda (Python 3.12) untuk routing method HTTP dan pemrosesan logika bisnis CRUD.
* **Storage Layer:** Amazon S3 (`equipment-loans-javier-2026`) untuk persistensi data berbasis objek JSON (`loans/{loanId}.json`).
* **Security & Observability:** AWS IAM Execution Role (`LabRole`) dengan hak akses S3 dan CloudWatch Logs.

## Endpoints
* `POST /loans`: Membuat catatan peminjaman baru
* `GET /loans`: Mengambil seluruh daftar peminjaman
* `PUT /loans/{loanId}`: Memperbarui status peminjaman (BORROWED / RETURNED)
* `DELETE /loans/{loanId}`: Menghapus catatan peminjaman

## Sample Request Payload (POST)
```json
{
  "loanId": "LN-001",
  "borrowerName": "Javier Yazid",
  "itemName": "Digital Oscilloscope",
  "quantity": 1,
  "loanDate": "2026-11-26",
  "status": "BORROWED"
}