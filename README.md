# Equipment Loans Serverless API (AWS Track C)

Implementasi arsitektur cloud serverless untuk sistem peminjaman alat menggunakan AWS Lambda, Amazon API Gateway, dan Amazon DynamoDB.

## Architecture
- **API Gateway:** HTTP API sebagai entry point RESTful HTTPS.
- **Compute:** AWS Lambda (Python 3.12) untuk logika bisnis CRUD.
- **Database:** Amazon DynamoDB (NoSQL, On-demand capacity).
- **Security:** IAM Role (`LabRole`) dengan prinsip least-privilege.

## Endpoints
- `POST /loans`: Membuat catatan peminjaman baru
- `GET /loans`: Mendapatkan semua daftar peminjaman
- `PUT /loans/{loanId}`: Memperbarui status peminjaman (BORROWED / RETURNED)
- `DELETE /loans/{loanId}`: Menghapus catatan peminjaman

## Sample Request Payload (POST)
```json
{
  "loanId": "LN-001",
  "borrowerName": "Javier",
  "itemName": "Oscilloscope",
  "quantity": 1,
  "loanDate": "2026-11-26",
  "status": "BORROWED"
}