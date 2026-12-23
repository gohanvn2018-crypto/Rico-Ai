# SYSTEM ARCHITECTURE – RICO AI

**Mã tài liệu:** RICO-ARCH-001  
**Phiên bản:** 1.0.0  
**Trạng thái:** Proposed  
**Dự án:** Rico AI  
**Loại tài liệu:** System Architecture Specification  
**Ngày cập nhật:** 23/12/2026

---

# 1. GIỚI THIỆU

## 1.1. Mục đích

Tài liệu này mô tả kiến trúc tổng thể của hệ thống Rico AI, bao gồm các thành phần phần mềm, cách thức tổ chức module, luồng xử lý dữ liệu, cơ chế phối hợp giữa các AI Agent, hệ thống quản lý tri thức, khả năng tích hợp bên ngoài và các yêu cầu bảo mật.

Tài liệu là cơ sở kỹ thuật để triển khai, kiểm thử, bảo trì và mở rộng hệ thống.

## 1.2. Phạm vi

Kiến trúc Rico AI bao gồm các nhóm chức năng chính:

- AI Research: Nghiên cứu, tìm kiếm và xác minh thông tin.
- AI Coding: Hỗ trợ lập trình và phát triển phần mềm.
- AI Analysis: Phân tích dữ liệu và yêu cầu.
- AI Review: Đánh giá chất lượng nội dung và mã nguồn.
- AI Testing: Hỗ trợ xây dựng và thực hiện kiểm thử.
- AI Knowledge: Quản lý, lưu trữ và truy xuất tri thức.
- Context Engine: Quản lý ngữ cảnh và thông tin cập nhật.
- Integration Layer: Kết nối với GitHub và các dịch vụ bên ngoài.

## 1.3. Định hướng kiến trúc

Rico AI sử dụng kiến trúc **Modular Monolith** trong giai đoạn đầu.

Các module được phân chia theo trách nhiệm nghiệp vụ nhưng cùng triển khai trong một ứng dụng backend thống nhất.

Định hướng này giúp giảm độ phức tạp triển khai, dễ kiểm soát dữ liệu và thuận tiện mở rộng. Khi hệ thống phát triển, từng module có thể được tách thành dịch vụ độc lập nếu thực sự cần thiết.

# 2. NGUYÊN TẮC THIẾT KẾ

Hệ thống tuân thủ các nguyên tắc:

1. Separation of Concerns: Mỗi module có trách nhiệm riêng.
2. Modularity: Các thành phần có giao diện giao tiếp rõ ràng.
3. Scalability: Có khả năng mở rộng khi lượng người dùng và dữ liệu tăng.
4. Security by Design: Bảo mật được xem xét ngay từ giai đoạn thiết kế.
5. Data Provenance: Thông tin quan trọng phải có nguồn gốc rõ ràng.
6. Human-in-the-Loop: Những thao tác có ảnh hưởng lớn cần được người dùng phê duyệt.
7. Observability: Có nhật ký và khả năng theo dõi hoạt động hệ thống.
8. Maintainability: Mã nguồn dễ đọc, kiểm thử và bảo trì.

# 3. KIẾN TRÚC TỔNG THỂ

## 3.1. Sơ đồ kiến trúc

```mermaid
flowchart TB
    U[User]
    FE[Frontend - React / TypeScript]
    API[Backend API - FastAPI]
    AUTH[Authentication & Authorization]
    ORCH[Agent Orchestrator]

    subgraph AGENTS[AI Agent Layer]
        R[Research Agent]
        C[Coding Agent]
        A[Analysis Agent]
        RV[Review Agent]
        T[Testing Agent]
        K[Knowledge Agent]
    end

    subgraph SERVICES[Core Services]
        CTX[Context Engine]
        RET[Retrieval Engine]
        ING[Ingestion Engine]
        SYN[Sync Engine]
        EVD[Evidence Validator]
    end

    subgraph DATA[Data Layer]
        DB[(PostgreSQL)]
        VDB[(Vector Storage - Optional)]
        FS[File Storage]
    end

    subgraph EXT[External Integrations]
        GH[GitHub]
        WEB[Web Research]
        LLM[AI Model Providers]
    end

    U --> FE
    FE --> API
    API --> AUTH
    AUTH --> ORCH
    ORCH --> AGENTS
    AGENTS --> SERVICES
    SERVICES --> DATA
    SERVICES --> EXT
    CTX --> ORCH
    RET --> K
    ING --> DB
    SYN --> GH
    EVD --> R
```

## 3.2. Các lớp kiến trúc

| Lớp | Thành phần | Trách nhiệm |
|---|---|---|
| Presentation | React, TypeScript | Giao diện người dùng |
| API | FastAPI | Tiếp nhận và xử lý yêu cầu |
| Security | Authentication, Authorization | Xác thực và phân quyền |
| Orchestration | Agent Orchestrator | Điều phối AI Agent |
| Agent | Research, Coding, Analysis... | Xử lý nghiệp vụ AI |
| Service | Context, Retrieval, Sync... | Dịch vụ dùng chung |
| Data | PostgreSQL, File Storage | Lưu trữ dữ liệu |
| Integration | GitHub, Web, AI Providers | Kết nối hệ thống ngoài |

## 3.3. Cấu trúc triển khai chuẩn

Backend được tổ chức theo Modular Monolith trong thư mục `backend/app`. Các miền nghiệp vụ nằm trong `modules/`; API routers nằm trong `api/v1/`; cấu hình, logging và xử lý lỗi nằm trong `core/`; kết nối dữ liệu và migration nằm trong `db/`; adapter dịch vụ ngoài nằm trong `integrations/`.

Frontend React + TypeScript được tổ chức trong `frontend/src`, chia theo app shell, components dùng chung, features, thư viện API và styles.

Cấu trúc chi tiết và trách nhiệm từng thư mục được quy định tại [Folder Specification](FOLDER_SPECIFICATION.md). Khi tài liệu có khác biệt, System Architecture xác định ranh giới kiến trúc; Folder Specification xác định đường dẫn và trách nhiệm thư mục cụ thể.

## 3.4. API Versioning

Tất cả API nghiệp vụ được đặt dưới prefix `/api/v1`. Ví dụ endpoint `/auth/login` trong API Specification có đường dẫn đầy đủ là `/api/v1/auth/login`. Health/readiness endpoints có thể nằm ngoài prefix để phục vụ kiểm tra vận hành.

# 4. KIẾN TRÚC BACKEND

## 4.1. Công nghệ

- Ngôn ngữ: Python.
- Framework: FastAPI.
- ORM: SQLAlchemy.
- Database Migration: Alembic.
- Kiểm thử: Pytest.
- Giao tiếp API: REST API.
- Xử lý tác vụ nền: Background Worker.
- Logging: Python Logging hoặc giải pháp tương đương.

## 4.2. Các module chính

### API Module

Tiếp nhận yêu cầu từ frontend, xác thực dữ liệu đầu vào và chuyển yêu cầu đến các dịch vụ nghiệp vụ.

### Agent Orchestrator

Quản lý vòng đời thực thi của các AI Agent.

Chức năng:

- Phân tích yêu cầu.
- Lựa chọn Agent phù hợp.
- Chia nhỏ nhiệm vụ.
- Điều phối các bước xử lý.
- Tổng hợp kết quả.
- Quản lý trạng thái thực thi.
- Xử lý lỗi và giới hạn thời gian.

### Research Agent

Thực hiện tìm kiếm, tổng hợp và đánh giá thông tin.

Yêu cầu:

- Thu thập nguồn.
- Phân tích nội dung.
- Kiểm tra độ tin cậy.
- Ghi nhận nguồn tham khảo.
- Phân biệt dữ liệu đã xác minh và chưa xác minh.

### Coding Agent

Hỗ trợ phát triển phần mềm.

Chức năng:

- Phân tích yêu cầu lập trình.
- Đề xuất cấu trúc dự án.
- Viết và chỉnh sửa mã nguồn.
- Phát hiện lỗi.
- Đề xuất phương án sửa lỗi.
- Hỗ trợ làm việc với GitHub.

Các thao tác ghi hoặc thay đổi mã nguồn cần tuân theo quyền được cấp và cơ chế phê duyệt.

### Analysis Agent

Phân tích yêu cầu, dữ liệu, cấu trúc hệ thống và các vấn đề kỹ thuật.

### Review Agent

Đánh giá chất lượng mã nguồn, tài liệu và kết quả đầu ra.

### Testing Agent

Hỗ trợ xây dựng test case, thực hiện kiểm thử và tổng hợp kết quả.

### Knowledge Agent

Quản lý tri thức, tìm kiếm thông tin đã lưu và kết nối dữ liệu giữa các dự án.

# 5. KIẾN TRÚC HỆ THỐNG TRI THỨC

## 5.1. Mục tiêu

Hệ thống tri thức giúp Rico AI lưu trữ, tổ chức và tái sử dụng thông tin từ các nguồn dữ liệu được cho phép.

## 5.2. Các thành phần

| Thành phần | Chức năng |
|---|---|
| Source Registry | Quản lý danh sách nguồn |
| Ingestion Engine | Tiếp nhận và chuẩn hóa dữ liệu |
| Knowledge Store | Lưu trữ tri thức |
| Retrieval Engine | Truy xuất thông tin |
| Context Engine | Xây dựng ngữ cảnh |
| Evidence Validator | Kiểm tra bằng chứng |
| Freshness Manager | Theo dõi độ mới dữ liệu |

## 5.3. Quy trình tiếp nhận tri thức

```mermaid
flowchart TD
    A[Data Sources] --> B[Data Collection]
    B --> C[Normalization]
    C --> D[Validation]
    D --> E[Deduplication]
    E --> F[Knowledge Storage]
    F --> G[Indexing]
    G --> H[Retrieval]
    H --> I[Context Assembly]
    I --> J[AI Agent]
```

## 5.4. Metadata của tri thức

Mỗi bản ghi tri thức cần có những thông tin cơ bản:

- ID.
- Tiêu đề.
- Nội dung.
- Nguồn dữ liệu.
- URL hoặc định danh nguồn nếu có.
- Thời điểm thu thập.
- Thời điểm xác minh.
- Phiên bản.
- Trạng thái xác minh.
- Quyền truy cập.
- Thông tin liên kết với dự án.

## 5.5. Trạng thái dữ liệu

Hệ thống sử dụng các trạng thái:

| Trạng thái | Ý nghĩa |
|---|---|
| Verified | Đã được xác minh |
| Cached | Dữ liệu lưu bộ nhớ đệm |
| Stale | Dữ liệu có thể đã cũ |
| Unverified | Chưa được xác minh |
| Unavailable | Không thể truy cập nguồn |

Rico AI không được tự động xem dữ liệu cũ hoặc chưa xác minh là thông tin hiện hành.

# 6. REAL-TIME CONTEXT ENGINE

## 6.1. Mục tiêu

Context Engine chịu trách nhiệm cung cấp ngữ cảnh phù hợp cho các AI Agent dựa trên yêu cầu hiện tại, lịch sử tác vụ và dữ liệu có liên quan.

## 6.2. Thành phần

- Context Collector.
- Context Normalizer.
- Context Retriever.
- Context Assembler.
- Freshness Manager.
- Context Cache.

## 6.3. Cơ chế cập nhật

Hệ thống kết hợp các phương thức:

1. On-demand Retrieval: Truy xuất khi người dùng yêu cầu.
2. Scheduled Synchronization: Đồng bộ theo lịch.
3. Webhook: Nhận thông báo thay đổi từ dịch vụ hỗ trợ webhook.
4. Cache Management: Quản lý dữ liệu đã lưu.
5. Version Tracking: Theo dõi thay đổi phiên bản.

Không phải mọi nguồn đều hỗ trợ cập nhật tức thời. Hệ thống phải thể hiện thời điểm đồng bộ gần nhất và trạng thái dữ liệu.

# 7. CƠ SỞ DỮ LIỆU

## 7.1. Công nghệ

- PostgreSQL: Cơ sở dữ liệu chính.
- SQLite: Phục vụ môi trường phát triển cục bộ.
- pgvector: Có thể tích hợp để hỗ trợ tìm kiếm vector.
- File Storage: Lưu trữ tài liệu và tệp dự án.

## 7.2. Các nhóm dữ liệu

| Nhóm | Dữ liệu |
|---|---|
| Users | Người dùng |
| Workspaces | Không gian làm việc |
| Projects | Dự án |
| Conversations | Hội thoại |
| Tasks | Nhiệm vụ |
| Agents | Cấu hình Agent |
| Knowledge | Tri thức |
| Sources | Nguồn dữ liệu |
| Documents | Tài liệu |
| Evidence | Bằng chứng |
| Integrations | Kết nối bên ngoài |
| Audit Logs | Nhật ký hoạt động |

## 7.3. Nguyên tắc quản lý dữ liệu

- Mỗi bản ghi có định danh duy nhất.
- Có thời điểm tạo và cập nhật.
- Có kiểm soát quyền truy cập.
- Có cơ chế kiểm tra tính hợp lệ.
- Hạn chế lưu trữ thông tin nhạy cảm không cần thiết.
- Có chính sách sao lưu và khôi phục.

# 8. FRONTEND ARCHITECTURE

## 8.1. Công nghệ

- React.
- TypeScript.
- HTML5.
- CSS3.
- REST API.

## 8.2. Các khu vực giao diện

1. Dashboard.
2. AI Chat.
3. Research Workspace.
4. Coding Workspace.
5. Project Management.
6. Knowledge Library.
7. GitHub Integration.
8. Settings.
9. Activity History.

## 8.3. Yêu cầu giao diện

- Responsive Design.
- Hiển thị trạng thái xử lý.
- Hiển thị lỗi rõ ràng.
- Quản lý phiên làm việc.
- Hỗ trợ thao tác trên máy tính và thiết bị di động.
- Không hiển thị dữ liệu khi người dùng không có quyền truy cập.

# 9. TÍCH HỢP HỆ THỐNG

## 9.1. GitHub Integration

Chức năng:

- Kết nối tài khoản GitHub.
- Truy cập repository được cấp quyền.
- Đọc cấu trúc thư mục.
- Đọc nội dung file.
- Phân tích mã nguồn.
- Hỗ trợ kiểm tra Pull Request.
- Theo dõi thay đổi repository.

Mọi quyền truy cập phải tuân theo phạm vi quyền mà người dùng cấp.

## 9.2. AI Model Integration

Hệ thống thiết kế lớp Model Provider để có thể tích hợp nhiều nhà cung cấp mô hình AI.

Trách nhiệm:

- Gửi yêu cầu đến mô hình.
- Quản lý cấu hình.
- Chuẩn hóa kết quả.
- Xử lý lỗi kết nối.
- Theo dõi giới hạn sử dụng.
- Quản lý timeout.

API key phải được lưu trữ an toàn và không được đưa vào mã nguồn công khai.

## 9.3. Web Research Integration

Cho phép truy xuất thông tin từ các nguồn web phù hợp với quyền
