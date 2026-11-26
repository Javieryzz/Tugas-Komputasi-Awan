# 2. deployment-plan

```markdown
# Deployment Plan: Equipment Loans Serverless API

## 1. Overview
Rencana deployment arsitektur Serverless (Track C) untuk manajemen peminjaman alat laboratorium menggunakan AWS Lambda, Lambda Function URL, dan Amazon S3. Arsitektur ini dipilih untuk meminimalkan biaya idle, menghindari hambatan izin IAM pada lingkungan lab sandbox, dan mempertahankan prinsip least privilege.

## 2. Infrastructure Setup Sequence

1. **Storage Layer (Amazon S3):**
   * Bucket Name: `equipment-loans-javier-2026`
   * Region: `us-east-1`
   * Storage Model: JSON Document Storage dengan prefix `loans/{loanId}.json`
   * Access: Private bucket, diakses secara terprogram melalui AWS SDK (boto3)

2. **Compute Layer (AWS Lambda):**
   * Function Name: `equipment-loans-api`
   * Runtime: Python 3.12
   * Architecture: x86_64
   * Execution Role: `LabRole` (IAM permissions untuk Amazon S3 dan CloudWatch Logs)
   * Routing Mechanism: Pemeriksaan properti `requestContext.http.method` dan parsing rute via `rawPath`

3. **Public Gateway Layer (Lambda Function URL):**
   * Auth Type: `NONE` (Public access untuk keperluan pengujian API)
   * CORS: Enabled
   * Allowed Methods: `GET`, `POST`, `PUT`, `DELETE`
   * Invoke Mode: `BUFFERED`

## 3. Testing & Verification Plan
* Pengujian fungsionalitas HTTP methods (GET, POST, PUT, DELETE) melalui `curl.exe` atau `Invoke-RestMethod`.
* Verifikasi persistensi file objek JSON pada direktori bucket `loans/` di konsol Amazon S3 setelah pemanggilan POST dan PUT.
* Pemantauan dan audit eksekusi fungsi melalui Amazon CloudWatch Logs.