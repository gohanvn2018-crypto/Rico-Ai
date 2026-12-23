# RICO AI – FOLDER SPECIFICATION

**Document ID:** RICO-DOC-001  
**Version:** 1.1.0  
**Status:** Proposed  
**Project:** Rico AI  
**Architecture:** Modular Monolith

## 1. Purpose

Tài liệu này quy định cấu trúc repository, trách nhiệm thư mục, ranh giới module, quy tắc phụ thuộc và tiêu chuẩn phát triển của Rico AI.

## 2. Architecture Principles

- Modular Monolith trong giai đoạn đầu.
- Separation of Concerns và Single Responsibility.
- Dependency Inversion; module nghiệp vụ không phụ thuộc trực tiếp vào framework.
- API là lớp giao tiếp, không chứa nghiệp vụ phức tạp.
- Tách Agent, dịch vụ tri thức, tích hợp và lưu trữ.
- Secure by Design, Least Privilege và Human Approval.
- Testability, Observability và Data Provenance.
- Chỉ đánh dấu chức năng hoàn thành sau khi có kiểm thử phù hợp.

## 3. Canonical Repository Structure

Cấu trúc mục tiêu được chuẩn hóa như sau:

```text
Rico-Ai/
├── README.md
├── .gitignore
├── .env.example
├── docker-compose.yml
├── backend/
│   ├── pyproject.toml
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   └── v1/
│   │   ├── core/
│   │   ├── db/
│   │   ├── modules/
│   │   │   ├── users/
│   │   │   ├── workspaces/
│   │   │   ├── projects/
│   │   │   ├── conversations/
│   │   │   ├── agents/
│   │   │   ├── knowledge/
│   │   │   ├── sources/
│   │   │   └── approvals/
│   │   └── integrations/
│   └── tests/
├── frontend/
│   ├── package.json
│   ├── index.html
│   └── src/
│       ├── app/
│       ├── components/
│       ├── features/
│       ├── lib/
│       └── styles/
├── docs/
│   ├── IMPLEMENTATION_STATUS.md
│   ├── ROADMAP.md
│   ├── api/
│   │   └── API_SPECIFICATION.md
│   ├── architecture/
│   │   ├── FOLDER_SPECIFICATION.md
│   │   ├── SYSTEM_ARCHITECTURE.md
│   │   └── REAL_TIME_CONTEXT_KNOWLEDGE.md
│   ├── development/
│   │   └── DEVELOPMENT_GUIDE.md
│   ├── product/
│   │   └── PRODUCT_SPECIFICATION.md
│   └── security/
│       └── SECURITY.md
├── scripts/
└── .github/
    └── workflows/
```

Đây là cấu trúc mục tiêu. Một thư mục chỉ được xem là đã triển khai khi có mã nguồn hoặc cấu hình thực tế tương ứng trong repository.

## 4. Root Directory Responsibilities

| Path | Responsibility |
|---|---|
| `backend/` | Backend application và business logic |
| `frontend/` | Giao diện người dùng |
| `docs/` | Tài liệu sản phẩm, kỹ thuật và trạng thái triển khai |
| `scripts/` | Script phát triển, kiểm tra và bảo trì |
| `.github/` | CI/CD và repository automation |
| `.env.example` | Danh sách biến môi trường mẫu, không chứa secret |
| `docker-compose.yml` | Cấu hình chạy nhiều thành phần cục bộ |

## 5. Backend Module Responsibilities

### 5.1 API Layer

Định nghĩa router, schema request/response, dependency injection và phiên bản API. Không đặt nghiệp vụ phức tạp trực tiếp trong router.

### 5.2 Core

Quản lý settings, logging, error handling, security primitives và cấu hình ứng dụng.

### 5.3 Database

Quản lý SQLAlchemy engine, session, base model và migrations.

### 5.4 Business Modules

- `users`: hồ sơ và tài khoản người dùng.
- `workspaces`: không gian làm việc và quyền thành viên.
- `projects`: dự án và metadata.
- `conversations`: hội thoại và tin nhắn.
- `agents`: Agent registry, orchestration và task execution.
- `knowledge`: tài liệu, chunk, retrieval và provenance.
- `sources`: đăng ký nguồn và metadata.
- `approvals`: yêu cầu phê duyệt và audit trạng thái.

Mỗi module cần định nghĩa schema, service, repository khi phù hợp và test riêng.

### 5.5 Integrations

Chứa adapter kết nối nhà cung cấp AI, GitHub và nguồn dữ liệu bên ngoài. Secret phải được lấy từ môi trường hoặc secret manager.

## 6. Frontend Responsibilities

- `app/`: khởi tạo ứng dụng, routing và providers.
- `components/`: component dùng chung.
- `features/`: tính năng theo miền nghiệp vụ.
- `lib/`: API client, tiện ích và cấu hình.
- `styles/`: design tokens và global styles.

Frontend không được tự quyết định quyền truy cập; mọi thao tác nhạy cảm phải được backend xác thực và phân quyền.

## 7. Knowledge and Data Governance

Mỗi bản ghi tri thức cần lưu tối thiểu:

- Source identifier và canonical URL khi có.
- Retrieved timestamp và published timestamp nếu có.
- Version hoặc content hash.
- License hoặc quyền sử dụng khi xác định được.
- Verification status và freshness status.
- Access scope và liên kết project/workspace.
- Thông tin provenance để truy ngược nguồn.

## 8. Security Requirements

- Không commit API key, password hoặc token.
- Dùng biến môi trường và file `.env` cục bộ được ignore.
- Áp dụng least privilege.
- Validate dữ liệu đầu vào.
- Xem nội dung truy xuất bên ngoài là untrusted data.
- Kiểm tra quyền trên backend cho từng tài nguyên.
- Yêu cầu approval cho thao tác ghi/xóa quan trọng.
- Ghi audit log nhưng không ghi secret.

## 9. Dependency Rules

1. API gọi service; service điều phối nghiệp vụ.
2. Service sử dụng repository/interface để truy cập dữ liệu.
3. Agent không được tự ý vượt qua authorization hoặc approval gate.
4. Integration adapter không được làm rò rỉ secret.
5. Frontend chỉ giao tiếp với backend qua API client.
6. Không tạo circular imports giữa các module.
7. Các module giao tiếp qua interface/schema rõ ràng.

## 10. Acceptance Criteria

- Cấu trúc thư mục thực tế phù hợp tài liệu.
- Mỗi module có trách nhiệm và ranh giới rõ.
- API prefix thống nhất.
- Có kiểm thử cho logic quan trọng.
- Secret không xuất hiện trong repository.
- Trạng thái triển khai được phân biệt với thiết kế mục tiêu.

## 11. Change History

| Version | Description | Status |
|---|---|---|
| 1.0.0 | Initial folder specification | Superseded |
| 1.1.0 | Align folder tree with Modular Monolith architecture | Proposed |
