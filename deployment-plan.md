# Deployment Plan - Equipment Loans Serverless API

## 1. Overview
Rencana deployment arsitektur Serverless (Track C) untuk manajemen peminjaman alat laboratorium menggunakan AWS Lambda, Amazon API Gateway, dan Amazon DynamoDB.

## 2. Infrastructure Setup Sequence
1. **Database Layer (Amazon DynamoDB):**
   - Table Name: `EquipmentLoans`
   - Partition Key: `loanId` (String)
   - Capacity Mode: On-Demand
2. **Compute Layer (AWS Lambda):**
   - Function Name: `equipment-loans-api`
   - Runtime: Python 3.12
   - Execution Role: `LabRole` (IAM permissions for DynamoDB & CloudWatch Logs)
   - Code: Single handler managing CRUD routes
3. **Gateway Layer (Amazon API Gateway HTTP API):**
   - Name: `EquipmentLoansAPI`
   - Target Integration: AWS Lambda (`equipment-loans-api`)
   - Routes:
     - `POST /loans`
     - `GET /loans`
     - `PUT /loans/{loanId}`
     - `DELETE /loans/{loanId}`
   - Stage: `$default` (Auto-deploy enabled)

## 3. Testing & Verification Plan
- Uji endpoint menggunakan `curl` atau Postman untuk seluruh siklus CRUD.
- Verifikasi konsistensi item di DynamoDB Console setelah operasi POST, PUT, dan DELETE.
- Cek log eksekusi pada CloudWatch Logs untuk memastikan tidak ada unhandled exception.