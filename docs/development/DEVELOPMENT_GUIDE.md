# DEVELOPMENT GUIDE – RICO AI

**Mã tài liệu:** RICO-DEV-001  
**Phiên bản:** 1.0.0  
**Trạng thái:** Proposed  
**Dự án:** Rico AI  
**Loại tài liệu:** Development Guide  
**Ngày cập nhật:** 23/12/2026

---

# 1. GIỚI THIỆU

## 1.1. Mục đích

Tài liệu này cung cấp hướng dẫn tiêu chuẩn cho quá trình phát triển phần mềm Rico AI.

Nội dung xác định môi trường lập trình, công nghệ sử dụng, cấu trúc mã nguồn, quy tắc lập trình, quy trình quản lý phiên bản, kiểm thử và triển khai.

Mục tiêu là đảm bảo các thành phần của Rico AI được xây dựng thống nhất, dễ bảo trì, có khả năng mở rộng và hạn chế lỗi trong quá trình phát triển.

## 1.2. Phạm vi

Tài liệu áp dụng cho các hoạt động:

- Thiết lập môi trường phát triển.
- Xây dựng Backend.
- Xây dựng Frontend.
- Phát triển AI Agent.
- Xây dựng hệ thống tri thức.
- Tích hợp API bên ngoài.
- Quản lý cơ sở dữ liệu.
- Kiểm thử phần mềm.
- Quản lý mã nguồn bằng Git và GitHub.
- Đóng gói và triển khai ứng dụng.

## 1.3. Môi trường phát triển chính

| Thành phần | Công nghệ |
|---|---|
| Hệ điều hành | Windows 11 |
| IDE | Visual Studio Code |
| Backend | Python |
| Backend Framework | FastAPI |
| Frontend | React |
| Frontend Language | TypeScript |
| Database | PostgreSQL |
| Local Database | SQLite |
| ORM | SQLAlchemy |
| Migration | Alembic |
| Testing Backend | Pytest |
| Testing Frontend | Vitest |
| Version Control | Git |
| Repository | GitHub |
| Container | Docker |

# 2. YÊU CẦU MÔI TRƯỜNG PHÁT TRIỂN

## 2.1. Phần cứng

Môi trường phát triển cần đáp ứng các yêu cầu tối thiểu:

- CPU hỗ trợ Windows 11.
- RAM đủ để chạy VS Code, backend và frontend.
- Dung lượng lưu trữ phù hợp với mã nguồn và dữ liệu dự án.
- Kết nối Internet ổn định khi sử dụng các dịch vụ AI và GitHub.

Cấu hình khuyến nghị:

- RAM: 16 GB trở lên.
- SSD: 256 GB trở lên.
- CPU: Intel Core i5 hoặc tương đương.

Đây là cấu hình khuyến nghị, không phải yêu cầu bắt buộc đối với mọi giai đoạn phát triển.

## 2.2. Phần mềm

Các công cụ cần cài đặt:

1. Windows 11.
2. Visual Studio Code.
3. Python.
4. Node.js LTS.
5. Git.
6. PostgreSQL.
7. Docker Desktop (khi cần).
8. Trình duyệt web hiện đại.

## 2.3. VS Code Extensions

Các extension đề xuất:

| Extension | Mục đích |
|---|---|
| Python | Hỗ trợ Python |
| Pylance | Phân tích mã Python |
| Python Debugger | Debug Python |
| ESLint | Kiểm tra JavaScript/TypeScript |
| Prettier | Định dạng mã nguồn |
| GitLens | Theo dõi lịch sử Git |
| Docker | Quản lý Docker |
| REST Client | Kiểm thử API |
| GitHub Pull Requests | Quản lý Pull Request |
| Markdown All in One | Hỗ trợ Markdown |

Extension chỉ được cài khi thực sự cần thiết và phải được kiểm tra nguồn phát hành.

# 3. THIẾT LẬP DỰ ÁN

## 3.1. Clone repository

Sử dụng terminal trong VS Code:

```bash
git clone https://github.com/gohanvn2018-crypto/Rico-Ai.git
```

Truy cập thư mục:

```bash
cd Rico-Ai
```

Mở dự án:

```bash
code .
```

## 3.2. Thiết lập Backend

Mở terminal PowerShell trong VS Code tại thư mục repository:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item ..\.env.example ..\.env
uvicorn app.main:app --reload
```

Nếu PowerShell chặn kích hoạt môi trường ảo, có thể chạy trực tiếp executable trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Backend mặc định chạy tại `http://127.0.0.1:8000`.

- Health: `http://127.0.0.1:8000/health`
- Readiness: `http://127.0.0.1:8000/ready`
- Swagger UI: `http://127.0.0.1:8000/docs`
- System status: `http://127.0.0.1:8000/api/v1/system/status`

Readiness hiện chỉ kiểm tra tiến trình ứng dụng; chưa kiểm tra database vì module database chưa được triển khai.

## 3.3. Thiết lập Frontend

Mở terminal PowerShell thứ hai tại thư mục repository:

```powershell
cd frontend
npm install
npm run dev
```

Vite mặc định chạy tại `http://127.0.0.1:5173`. Giao diện hiện tại kiểm tra endpoint health của Backend và hiển thị trạng thái kết nối. Các Agent và chức năng AI vẫn là module dự kiến, chưa được kích hoạt.

## 3.4. Cấu hình môi trường

Repository cung cấp file `.env.example` ở thư mục gốc. Sao chép thành `.env`:

```powershell
Copy-Item .env.example .env
```

Cấu hình mẫu:

```env
APP_NAME=Rico AI API
APP_ENV=development
APP_VERSION=0.1.0
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Backend đọc cấu hình từ file `.env` ở thư mục gốc khi chạy từ thư mục `backend`. Frontend sử dụng API URL mặc định `http://127.0.0.1:8000`; nếu cần thay đổi, cấu hình biến `VITE_API_BASE_URL` trong file môi trường đặt trong thư mục `frontend`.

Không commit file `.env` thực tế hoặc thông tin xác thực lên GitHub. File `.env.example` chỉ được chứa giá trị mẫu không nhạy cảm.

# 4. QUY TẮC TỔ CHỨC MÃ NGUỒN

## 4.1. Backend

Cấu trúc dự kiến:

```text
backend/
├── app/
│   ├── main.py
│   ├── api/
│   │   └── v1/
│   ├── core/
│   ├── models/
│   ├── schemas/
│   ├── repositories/
│   ├── services/
│   ├── agents/
│   │   ├── research/
│   │   ├── coding/
│   │   ├── analysis/
│   │   ├── review/
│   │   ├── testing/
│   │   └── knowledge/
│   ├── modules/
│   │   ├── ingestion/
│   │   ├── retrieval/
│   │   ├── sync/
│   │   ├── knowledge_graph/
│   │   └── evaluation/
│   ├── integrations/
│   └── workers/
├── tests/
├── migrations/
├── requirements.txt
└── Dockerfile
```

## 4.2. Frontend

Cấu trúc dự kiến:

```text
frontend/
├── public/
├── src/
│   ├── assets/
│   ├── components/
│   ├── layouts/
│   ├── pages/
│   ├── features/
│   ├── hooks/
│   ├── services/
│   ├── stores/
│   ├── types/
│   ├── utils/
│   ├── App.tsx
│   └── main.tsx
├── tests/
├── package.json
└── tsconfig.json
```

## 4.3. Nguyên tắc tổ chức

- Mỗi module đảm nhiệm một nhóm chức năng cụ thể.
- Không đặt toàn bộ nghiệp vụ trong một file.
- Hạn chế phụ thuộc vòng giữa các module.
- Tách logic nghiệp vụ khỏi giao diện.
- Tách truy cập database khỏi xử lý nghiệp vụ.
- Tái sử dụng thành phần khi phù hợp.
- Không tạo module chỉ để tăng số lượng thư mục.

# 5. QUY TẮC LẬP TRÌNH

## 5.1. Python

Các quy tắc:

- Tuân thủ PEP 8.
- Sử dụng type hints.
- Đặt tên biến và hàm rõ nghĩa.
- Viết docstring cho thành phần quan trọng.
- Không sử dụng biến toàn cục tùy tiện.
- Xử lý exception có kiểm soát.
- Không để lộ thông tin nhạy cảm trong exception.

Ví dụ:

```python
def calculate_task_priority(
    importance: int,
    urgency: int
) -> int:
    """Calculate task priority from importance and urgency."""
    return importance + urgency
```

## 5.2. TypeScript

Các quy tắc:

- Sử dụng TypeScript strict mode.
- Ưu tiên interface và type rõ ràng.
- Tránh sử dụng any nếu không cần thiết.
- Tách component theo chức năng.
- Quản lý trạng thái có tổ chức.
- Xử lý loading, error và empty state.
- Đảm bảo giao diện responsive.

Ví dụ:

```typescript
interface AgentTask {
  id: string;
  name: string;
  status: "pending" | "running" | "completed" | "failed";
}

function getTaskStatus(task: AgentTask): string {
  return task.status;
}
```

## 5.3. Quy tắc đặt tên

| Thành phần | Quy tắc | Ví dụ |
|---|---|---|
| Python file | snake_case | user_service.py |
| Python function | snake_case | get_user() |
| Python class | PascalCase | UserService |
| TypeScript file | camelCase hoặc PascalCase theo loại file | userService.ts |
| React Component | PascalCase | Dashboard.tsx |
| Constant | UPPER_SNAKE_CASE | API_BASE_URL |
| Database table | snake_case | user_accounts |

# 6. BACKEND DEVELOPMENT

## 6.1. API Layer

API Layer có trách nhiệm:

- Nhận request.
- Xác thực người dùng.
- Kiểm tra dữ liệu.
- Kiểm tra quyền.
- Gọi service phù hợp.
- Trả response thống nhất.

Không đặt toàn bộ logic nghiệp vụ trực tiếp trong API endpoint.

## 6.2. Service Layer

Service Layer xử lý nghiệp vụ chính.

Ví dụ:

- UserService.
- ProjectService.
- AgentService.
- ResearchService.
- KnowledgeService.
- GitHubService.

## 6.3. Repository Layer

Repository Layer chịu trách nhiệm truy cập và thao tác dữ liệu.

Các thao tác database cần được tổ chức thống nhất để dễ kiểm thử và bảo trì.

## 6.4. Agent Development

Mỗi Agent cần có:

- Agent ID.
- Tên.
- Mô tả.
- Input Schema.
- Output Schema.
- Danh sách công cụ được phép.
- Giới hạn thực thi.
- Cơ chế xử lý lỗi.
- Quy trình ghi nhật ký.

Agent phải tuân thủ quyền truy cập và chính sách bảo mật của hệ thống.

# 7. FRONTEND DEVELOPMENT

## 7.1. Component Architecture

Giao diện được tổ chức thành các component có trách nhiệm riêng.

Các nhóm component:

- Layout Components.
- Navigation Components.
- Chat Components.
- Agent Components.
- Project Components.
- Knowledge Components.
- Form Components.
- Feedback Components.

## 7.2. State Management

Quản lý trạng thái theo phạm vi sử dụng.

Các trạng thái cần quan tâm:

- Authentication State.
- Workspace State.
- Project State.
- Conversation State.
- Agent Task State.
- UI State.

Không lưu thông tin xác thực nhạy cảm trong localStorage nếu có phương án lưu trữ an toàn hơn.

## 7.3. API Communication

Frontend gọi backend thông qua lớp API Client.

Yêu cầu:

- Có timeout.
- Xử lý lỗi tập trung.
- Kiểm tra response.
- Quản lý trạng thái loading.
- Không để lộ API key của dịch vụ AI trên trình duyệt.

# 8. DATABASE DEVELOPMENT

## 8.1. Nguyên tắc

- Sử dụng SQLAlchemy để thao tác dữ liệu.
- Sử dụng Alembic để quản lý migration.
- Thiết kế quan hệ dữ liệu rõ ràng.
- Xác định khóa chính và khóa ngoại.
- Tạo index khi cần thiết.
- Kiểm tra tính toàn vẹn dữ liệu.

## 8.2. Migration

Mỗi thay đổi cấu trúc database cần được quản lý bằng migration.

Ví dụ:

```bash
alembic revision --autogenerate -m "create user table"
```

Áp dụng migration:

```bash
alembic upgrade head
```

Không chỉnh sửa schema production trực tiếp mà không có quy trình kiểm soát.

## 8.3. Database Testing

Kiểm thử:

- CRUD.
- Quan hệ giữa bảng.
- Ràng buộc dữ liệu.
- Phân quyền truy cập.
- Migration.
- Khôi phục dữ liệu.

# 9. AI DEVELOPMENT WORKFLOW

## 9.1. Nguyên tắc sử dụng AI

AI được sử dụng để hỗ trợ:

- Phân tích yêu cầu.
- Thiết kế kiến trúc.
- Viết mã nguồn.
- Giải thích mã nguồn.
- Tìm lỗi.
- Viết test.
- Review code.
- Tạo tài liệu.

Mọi kết quả do AI tạo ra cần được kiểm tra trước khi tích hợp vào dự án.

## 9.2. Quy trình phát triển với AI

```mermaid
flowchart TD
    A[Define Requirement] --> B[Analyze Requirement]
    B --> C[Design Solution]
    C --> D[Generate Code]
    D --> E[Review Code]
    E --> F[Run Tests]
    F --> G{Tests Passed?}
    G -->|No| H[Fix Bugs]
    H --> E
    G -->|Yes| I[Human Approval]
    I --> J[Commit Changes]
```

## 9.3. Quy tắc AI Coding

- Không yêu cầu AI sửa toàn bộ dự án khi chưa phân tích phạm vi.
- Không chấp nhận mã nguồn chưa kiểm tra.
- Không đưa secret vào prompt.
- Không tự động chạy lệnh có ảnh hưởng lớn.
- Không ghi đè dữ liệu quan trọng nếu chưa có bản sao lưu.
- Yêu cầu AI giải thích các thay đổi đáng kể.
- Kiểm thử sau mỗi thay đổi.

# 10. GIT VÀ GITHUB WORKFLOW

## 10.1. Quy tắc branch

Các nhánh dự kiến:

| Branch | Mục đích |
|---|---|
| main | Phiên bản ổn định |
| develop | Tích hợp phát triển |
| feature/* | Phát triển tính năng |
| fix/* | Sửa lỗi |
| docs/* | Cập nhật tài liệu |

## 10.2. Commit Convention

Sử dụng Conventional Commits.

| Prefix | Mục đích |
|---|---|
| feat | Thêm tính năng |
| fix | Sửa lỗi |
| docs | Cập nhật tài liệu |
| refactor | Tái cấu trúc |
| test | Thêm hoặc sửa kiểm thử |
| chore | Công việc bảo trì |
| perf | Tối ưu hiệu suất |

Ví dụ:

```bash
git add .
git commit -m "feat: add research agent"
git push origin main
```

Trong quy trình có nhiều thành viên, nên tạo Pull Request thay vì đẩy trực tiếp lên main.

## 10.3. Pull Request

Mỗi Pull Request nên có:

- Mô tả thay đổi.
- Lý do thay đổi.
- Phạm vi ảnh hưởng.
- Kết quả kiểm thử.
- Ảnh chụp giao diện nếu liên quan.
- Các vấn đề còn tồn tại.

# 11. TESTING WORKFLOW

## 11.1. Backend Testing

Sử dụng Pytest.

Chạy toàn bộ test:

```bash
pytest
```

Chạy test có báo cáo chi tiết:

```bash
pytest -v
```

## 11.2. Frontend Testing

Sử dụng Vitest.

Các bài kiểm thử cần tập trung vào:

- Component rendering.
- User interaction.
- Form validation.
- API integration.
- Error handling.
- State management.

## 11.3. Testing Levels

| Loại kiểm thử | Mục đích |
|---|---|
| Unit Test | Kiểm tra từng đơn vị chức năng |
| Integration Test | Kiểm tra tương tác giữa module |
| API Test | Kiểm tra endpoint |
| E2E Test | Kiểm tra toàn bộ luồng |
| Security Test | Kiểm tra bảo mật |
| Performance Test | Đánh giá hiệu suất |
| AI Evaluation | Đánh giá chất lượng Agent |

## 11.4. Bug Management

Mỗi lỗi cần được ghi nhận với:

- Bug ID.
- Tiêu đề.
- Mô tả.
- Các bước tái hiện.
- Kết quả mong đợi.
- Kết quả thực tế.
- Mức độ nghiêm trọng.
- Trạng thái xử lý.

# 12. LOGGING VÀ DEBUGGING

## 12.1. Logging

Backend cần ghi nhận:

- Thời điểm.
- Mức độ log.
- Module.
- Request ID.
- Task ID nếu có.
- Thông báo.
- Kết quả xử lý.

Các mức log:

- DEBUG.
- INFO.
- WARNING.
- ERROR.
- CRITICAL.

Không ghi mật khẩu, token hoặc API key vào log.

## 12.2. Debugging

Quy trình sửa lỗi:

1. Xác định lỗi.
2. Tái hiện lỗi.
3. Kiểm tra log.
4. Xác định nguyên nhân.
5. Đề xuất phương án sửa.
6. Thực hiện thay đổi.
7. Chạy kiểm thử.
8. Xác nhận kết quả.
9. Cập nhật tài liệu nếu cần.

# 13. DEPENDENCY MANAGEMENT

## 13.1. Backend Dependencies

Các thư viện phải được khai báo trong requirements.txt hoặc cơ chế quản lý dependency tương đương.

## 13.2. Frontend Dependencies

Các package phải được quản lý bằng package.json và lockfile.

## 13.3. Quy tắc

- Hạn chế thư viện không cần thiết.
- Ưu tiên thư viện có cộng đồng và bảo trì tốt.
- Kiểm tra giấy phép sử dụng.
- Kiểm tra lỗ hổng bảo mật.
- Không tự ý nâng cấp dependency quan trọng trong môi trường production.
- Ghi nhận thay đổi phiên bản.

# 14. DOCUMENTATION STANDARDS

Mỗi module cần có tài liệu mô tả:

- Mục đích.
- Phạm vi.
- Cấu trúc.
- Input.
- Output.
- API liên quan.
- Dependency.
- Quy trình hoạt động.
- Hướng dẫn kiểm thử.
- Những giới hạn đã biết.

Tài liệu phải được cập nhật khi thay đổi kiến trúc hoặc hành vi của hệ thống.

# 15. DEPLOYMENT WORKFLOW

## 15.1. Các môi trường

| Môi trường | Mục đích |
|---|---|
| Development | Phát triển |
| Testing | Kiểm thử |
| Staging | Kiểm tra trước phát hành |
| Production | Vận hành chính thức |

## 15.2. Quy trình triển khai

1. Hoàn thành tính năng.
2. Review mã nguồn.
3. Chạy kiểm thử.
4. Kiểm tra bảo mật.
5. Đóng gói ứng dụng.
6. Triển khai staging.
7. Xác nhận kết quả.
8. Phê duyệt phát hành.
9. Triển khai production.
10. Theo dõi sau triển
