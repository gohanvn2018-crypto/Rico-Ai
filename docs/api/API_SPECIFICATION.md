# API SPECIFICATION – RICO AI

**Mã tài liệu:** RICO-API-001  
**Phiên bản:** 1.0.0  
**Trạng thái:** Proposed  
**Dự án:** Rico AI  
**Loại tài liệu:** API Specification  
**Ngày cập nhật:** 23/12/2026

---

# 1. GIỚI THIỆU

## 1.1. Mục đích

Tài liệu này quy định cấu trúc, quy tắc và đặc tả giao tiếp API của hệ thống Rico AI.

API là lớp giao tiếp giữa Frontend, Backend, AI Agent, hệ thống tri thức và các dịch vụ tích hợp bên ngoài.

Mục tiêu:

- Chuẩn hóa phương thức giao tiếp.
- Đảm bảo tính nhất quán dữ liệu.
- Hỗ trợ mở rộng chức năng.
- Kiểm soát quyền truy cập.
- Tối ưu khả năng bảo trì và kiểm thử.
- Tạo cơ sở triển khai Backend và Frontend độc lập.

## 1.2. Phạm vi

Tài liệu bao gồm:

1. Authentication API.
2. User API.
3. Workspace API.
4. Project API.
5. Conversation API.
6. Agent API.
7. Research API.
8. Coding API.
9. Analysis API.
10. Review API.
11. Testing API.
12. Knowledge API.
13. Source API.
14. Integration API.
15. Task API.
16. System API.

## 1.3. Công nghệ

| Thành phần | Công nghệ |
|---|---|
| Backend | Python |
| Framework | FastAPI |
| Protocol | HTTP/HTTPS |
| Data Format | JSON |
| API Style | REST |
| Authentication | JWT hoặc session phù hợp |
| Documentation | OpenAPI / Swagger |
| Database | PostgreSQL |
| Frontend | React + TypeScript |

# 2. API DESIGN PRINCIPLES

## 2.1. Quy tắc chung

- Sử dụng RESTful API.
- Sử dụng JSON cho request và response.
- Sử dụng HTTP status code phù hợp.
- Có kiểm tra dữ liệu đầu vào.
- Có xác thực và phân quyền.
- Có quản lý phiên bản API.
- Có cơ chế xử lý lỗi thống nhất.
- Không trả về thông tin nhạy cảm.

## 2.2. API Base URL

**Quy tắc ghép đường dẫn:** Các endpoint trong những bảng bên dưới được ghi dưới dạng suffix, ví dụ `/auth/login`. Đường dẫn đầy đủ được ghép với prefix `/api/v1`, do đó endpoint đăng nhập là `/api/v1/auth/login`. Các endpoint vận hành như `/health`, `/ready` và `/version` có thể được đặt ngoài prefix phiên bản.


Môi trường phát triển:

```text
http://127.0.0.1:8000/api/v1
```

Môi trường production:

```text
https://api.example.com/api/v1
```

Địa chỉ production trên chỉ là ví dụ, chưa phải domain thực tế của Rico AI.

## 2.3. HTTP Methods

| Method | Chức năng |
|---|---|
| GET | Truy xuất dữ liệu |
| POST | Tạo mới hoặc thực hiện tác vụ |
| PUT | Thay thế tài nguyên |
| PATCH | Cập nhật một phần |
| DELETE | Xóa tài nguyên |

## 2.4. Naming Convention

Endpoint sử dụng danh từ số nhiều khi phù hợp.

Ví dụ:

```text
/api/v1/users
/api/v1/projects
/api/v1/agents
/api/v1/knowledge
```

Tên endpoint sử dụng chữ thường và dấu gạch ngang khi cần.

# 3. AUTHENTICATION API

## 3.1. Mục đích

Quản lý xác thực, đăng nhập, đăng xuất và trạng thái phiên người dùng.

## 3.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| POST | /auth/register | Đăng ký |
| POST | /auth/login | Đăng nhập |
| POST | /auth/refresh | Làm mới token |
| POST | /auth/logout | Đăng xuất |
| GET | /auth/me | Thông tin tài khoản hiện tại |

## 3.3. Login Request

```json
{
  "email": "user@example.com",
  "password": "user_password"
}
```

## 3.4. Login Response

```json
{
  "success": true,
  "data": {
    "access_token": "example_access_token",
    "token_type": "bearer",
    "expires_in": 1800,
    "user": {
      "id": "user_001",
      "email": "user@example.com"
    }
  }
}
```

Đây là cấu trúc minh họa. Token thực tế phải do hệ thống xác thực tạo ra.

## 3.5. Security Requirements

- Không lưu mật khẩu dạng văn bản thuần.
- Không trả mật khẩu trong response.
- Kiểm tra trạng thái tài khoản.
- Có giới hạn đăng nhập thất bại.
- Token phải có thời hạn.
- Có cơ chế thu hồi phiên phù hợp.

# 4. USER API

## 4.1. Mục đích

Quản lý thông tin tài khoản người dùng.

## 4.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /users/me | Lấy thông tin cá nhân |
| PATCH | /users/me | Cập nhật thông tin |
| DELETE | /users/me | Yêu cầu xóa tài khoản |

## 4.3. User Response

```json
{
  "success": true,
  "data": {
    "id": "user_001",
    "email": "user@example.com",
    "display_name": "Rico User",
    "created_at": "2026-12-23T10:00:00Z"
  }
}
```

# 5. WORKSPACE API

## 5.1. Mục đích

Quản lý không gian làm việc và thành viên.

## 5.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /workspaces | Danh sách workspace |
| POST | /workspaces | Tạo workspace |
| GET | /workspaces/{workspace_id} | Chi tiết workspace |
| PATCH | /workspaces/{workspace_id} | Cập nhật workspace |
| DELETE | /workspaces/{workspace_id} | Xóa workspace |
| GET | /workspaces/{workspace_id}/members | Danh sách thành viên |

## 5.3. Create Workspace Request

```json
{
  "name": "My Workspace",
  "description": "Workspace for Rico AI projects"
}
```

# 6. PROJECT API

## 6.1. Mục đích

Quản lý dự án phần mềm và tài liệu liên quan.

## 6.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /projects | Danh sách dự án |
| POST | /projects | Tạo dự án |
| GET | /projects/{project_id} | Chi tiết dự án |
| PATCH | /projects/{project_id} | Cập nhật dự án |
| DELETE | /projects/{project_id} | Xóa dự án |
| GET | /projects/{project_id}/tasks | Danh sách nhiệm vụ |

## 6.3. Create Project Request

```json
{
  "name": "Rico Audio",
  "description": "Audio monitoring and evaluation system",
  "workspace_id": "workspace_001"
}
```

# 7. CONVERSATION API

## 7.1. Mục đích

Quản lý hội thoại giữa người dùng và Rico AI.

## 7.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /conversations | Danh sách hội thoại |
| POST | /conversations | Tạo hội thoại |
| GET | /conversations/{id} | Chi tiết hội thoại |
| DELETE | /conversations/{id} | Xóa hội thoại |
| GET | /conversations/{id}/messages | Danh sách tin nhắn |
| POST | /conversations/{id}/messages | Gửi tin nhắn |

## 7.3. Send Message Request

```json
{
  "content": "Phân tích cấu trúc dự án của tôi",
  "agent_id": "analysis",
  "context": {
    "project_id": "project_001"
  }
}
```

## 7.4. Message Response

```json
{
  "success": true,
  "data": {
    "message_id": "message_001",
    "conversation_id": "conversation_001",
    "role": "assistant",
    "content": "Kết quả phân tích...",
    "created_at": "2026-12-23T10:00:00Z"
  }
}
```

# 8. AGENT API

## 8.1. Mục đích

Quản lý các AI Agent và quá trình thực thi nhiệm vụ.

## 8.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /agents | Danh sách Agent |
| GET | /agents/{agent_id} | Thông tin Agent |
| POST | /agents/{agent_id}/execute | Thực thi Agent |
| GET | /agents/{agent_id}/status | Trạng thái Agent |

## 8.3. Agent List

Các Agent dự kiến:

- research
- coding
- analysis
- review
- testing
- knowledge

## 8.4. Execute Agent Request

```json
{
  "task": "Analyze the project architecture",
  "context": {
    "project_id": "project_001"
  },
  "options": {
    "include_sources": true
  }
}
```

## 8.5. Execute Agent Response

```json
{
  "success": true,
  "data": {
    "task_id": "task_001",
    "agent_id": "analysis",
    "status": "pending"
  }
}
```

Tác vụ có thể được xử lý bất đồng bộ. Frontend sử dụng Task API để theo dõi kết quả.

# 9. RESEARCH API

## 9.1. Mục đích

Hỗ trợ tìm kiếm, nghiên cứu, tổng hợp và xác minh thông tin.

## 9.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| POST | /research/search | Tìm kiếm |
| POST | /research/analyze | Phân tích kết quả |
| POST | /research/verify | Kiểm tra thông tin |
| GET | /research/{research_id} | Chi tiết nghiên cứu |

## 9.3. Research Request

```json
{
  "query": "Research modern AI agent architectures",
  "options": {
    "include_sources": true,
    "verify_claims": true
  }
}
```

## 9.4. Research Response

```json
{
  "success": true,
  "data": {
    "research_id": "research_001",
    "status": "pending",
    "sources": []
  }
}
```

Kết quả cuối cùng cần lưu thông tin nguồn, URL nếu có và thời điểm truy xuất.

# 10. CODING API

## 10.1. Mục đích

Hỗ trợ phân tích, tạo và đánh giá mã nguồn.

## 10.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| POST | /coding/analyze | Phân tích mã nguồn |
| POST | /coding/generate | Đề xuất mã nguồn |
| POST | /coding/review | Đánh giá mã nguồn |
| POST | /coding/fix | Đề xuất sửa lỗi |

## 10.3. Coding Request

```json
{
  "task": "Create a user authentication service",
  "language": "python",
  "project_id": "project_001"
}
```

## 10.4. Coding Security

- Không thực thi mã chưa được kiểm tra.
- Không tự ý ghi đè repository.
- Không để lộ secret.
- Kiểm tra phạm vi file bị ảnh hưởng.
- Yêu cầu phê duyệt trước thao tác ghi quan trọng.

# 11. ANALYSIS API

## 11.1. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| POST | /analysis/requirements | Phân tích yêu cầu |
| POST | /analysis/data | Phân tích dữ liệu |
| POST | /analysis/architecture | Phân tích kiến trúc |
| POST | /analysis/report | Tạo báo cáo |

## 11.2. Request

```json
{
  "analysis_type": "architecture",
  "input": "Analyze the Rico AI architecture",
  "project_id": "project_001"
}
```

# 12. REVIEW API

## 12.1. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| POST | /review/code | Review mã nguồn |
| POST | /review/document | Review tài liệu |
| POST | /review/security | Review bảo mật |
| GET | /review/{review_id} | Kết quả review |

## 12.2. Review Response

```json
{
  "success": true,
  "data": {
    "review_id": "review_001",
    "status": "completed",
    "findings": [],
    "summary": "Review completed"
  }
}
```

# 13. TESTING API

## 13.1. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| POST | /testing/create-test | Tạo test case |
| POST | /testing/run | Chạy kiểm thử |
| GET | /testing/results/{id} | Xem kết quả |
| GET | /testing/reports/{id} | Báo cáo kiểm thử |

## 13.2. Testing Request

```json
{
  "project_id": "project_001",
  "test_type": "unit",
  "target": "backend"
}
```

# 14. KNOWLEDGE API

## 14.1. Mục đích

Quản lý tri thức và hỗ trợ truy xuất thông tin.

## 14.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /knowledge | Danh sách tri thức |
| POST | /knowledge | Tạo bản ghi |
| GET | /knowledge/{id} | Chi tiết |
| PATCH | /knowledge/{id} | Cập nhật |
| DELETE | /knowledge/{id} | Xóa |
| POST | /knowledge/search | Tìm kiếm |
| POST | /knowledge/ingest | Tiếp nhận dữ liệu |

## 14.3. Knowledge Request

```json
{
  "title": "AI Agent Architecture",
  "content": "Knowledge content...",
  "source_id": "source_001",
  "tags": [
    "AI",
    "Architecture"
  ]
}
```

## 14.4. Knowledge Search Request

```json
{
  "query": "How does the Agent Orchestrator work?",
  "limit": 10
}
```

Kết quả truy xuất phải tuân thủ quyền truy cập của người dùng và workspace.

# 15. SOURCE API

## 15.1. Mục đích

Quản lý nguồn dữ liệu của hệ thống tri thức.

## 15.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /sources | Danh sách nguồn |
| POST | /sources | Thêm nguồn |
| GET | /sources/{id} | Chi tiết nguồn |
| PATCH | /sources/{id} | Cập nhật nguồn |
| DELETE | /sources/{id} | Xóa nguồn |
| POST | /sources/{id}/sync | Đồng bộ nguồn |

## 15.3. Source Metadata

Mỗi nguồn cần lưu:

- Source ID.
- Name.
- Type.
- URL hoặc định danh nguồn.
- Owner.
- Access Scope.
- Last Synced At.
- Verification Status.

# 16. INTEGRATION API

## 16.1. Mục đích

Quản lý kết nối với dịch vụ bên ngoài.

## 16.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /integrations | Danh sách kết nối |
| POST | /integrations/github/connect | Kết nối GitHub |
| DELETE | /integrations/{id} | Ngắt kết nối |
| GET | /integrations/{id}/status | Trạng thái kết nối |
| GET | /integrations/github/repositories | Danh sách repository |

## 16.3. Security

- Sử dụng OAuth hoặc GitHub App phù hợp.
- Không trả token nhạy cảm về frontend.
- Lưu credential an toàn.
- Có cơ chế thu hồi quyền.
- Kiểm tra phạm vi quyền truy cập repository.

# 17. TASK API

## 17.1. Mục đích

Theo dõi các tác vụ chạy nền của hệ thống.

## 17.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /tasks | Danh sách tác vụ |
| GET | /tasks/{task_id} | Chi tiết tác vụ |
| POST | /tasks/{task_id}/cancel | Hủy tác vụ |
| GET | /tasks/{task_id}/events | Sự kiện tác vụ |

## 17.3. Task Status

Các trạng thái:

- pending
- running
- waiting_approval
- completed
- failed
- cancelled

## 17.4. Task Response

```json
{
  "success": true,
  "data": {
    "task_id": "task_001",
    "status": "running",
    "progress": 40,
    "created_at": "2026-12-23T10:00:00Z"
  }
}
```

Progress là thông tin tùy chọn. Không phải mọi tác vụ đều có thể đo lường tiến độ chính xác.

# 18. APPROVAL API

## 18.1. Mục đích

Quản lý yêu cầu xác nhận đối với thao tác có tác động quan trọng.

## 18.2. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /approvals | Danh sách yêu cầu |
| GET | /approvals/{id} | Chi tiết |
| POST | /approvals/{id}/approve | Phê duyệt |
| POST | /approvals/{id}/reject | Từ chối |

## 18.3. Nguyên tắc

- Xác định rõ hành động cần thực hiện.
- Hiển thị tài nguyên bị ảnh hưởng.
- Kiểm tra quyền người phê duyệt.
- Lưu thời điểm và kết quả phê duyệt.
- Không thực hiện hành động nếu chưa đủ điều kiện xác nhận.

# 19. SYSTEM API

## 19.1. Endpoint

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /health | Kiểm tra tình trạng ứng dụng |
| GET | /ready | Kiểm tra khả năng tiếp nhận yêu cầu |
| GET | /version | Phiên bản ứng dụng |

Không trả thông tin cấu hình bí mật hoặc dữ liệu nội bộ nhạy cảm qua endpoint công khai.

# 20. RESPONSE STANDARD

## 20.1. Success Response

```json
{
  "success": true,
  "data": {},
  "meta": {
    "request_id": "request_001"
  }
}
```

## 20.2. Error Response

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid request data",
    "details": []
  },
  "meta": {
    "request_id": "request_001"
  }
}
```

Không trả stack trace hoặc thông tin nhạy cảm trong response production.

# 21. HTTP STATUS CODES

| Code | Ý nghĩa |
|---|---|
| 200 | Thành công |
| 201 | Tạo mới thành công |
| 202 | Đã tiếp nhận tác vụ |
| 204 | Thành công, không có nội dung |
| 400 | Request không hợp lệ |
| 401 | Chưa xác thực |
| 403 | Không có quyền |
| 404 | Không tìm thấy |
| 409 | Xung đột dữ liệu |
| 422 | Dữ liệu không đạt validation |
| 429 | Quá nhiều yêu cầu |
| 500 | Lỗi hệ thống |
| 502 | Lỗi từ dịch vụ trung gian |
| 503 | Dịch vụ tạm thời không khả dụng |

# 22. PAGINATION, FILTERING AND SORTING

## 22.1. Pagination

Các endpoint trả về danh sách nên hỗ trợ phân trang.

Ví dụ:

```text
GET /api/v1/projects?page=1&limit=20
```

## 22.2. Response

```json
{
  "success": true,
  "data": [],
  "meta": {
    "page": 1,
    "limit": 20,
    "total": 100,
    "total_pages": 5
  }
}
```

## 22.3. Filtering

Cho phép lọc theo các trường hợp lệ của từng endpoint.

Không chấp nhận tùy ý tên trường hoặc biểu thức truy vấn do client gửi lên.

# 23. ASYNCHRONOUS PROCESSING

## 23.1. Mục đích

Các tác vụ AI có thời gian xử lý dài cần được thực thi bất đồng bộ.

Ví dụ:

- Research.
- Code Review.
- Testing.
- Knowledge Ingestion.
- Data Synchronization.

## 23.2. Quy trình

1. Client gửi request.
2. API kiểm tra dữ liệu và quyền.
3. Backend tạo Task.
4. Worker nhận Task.
5. Task được thực thi.
6. Trạng thái được cập nhật.
7. Client truy vấn kết quả.

## 23.3. Event Delivery

Có thể sử dụng polling ở giai đoạn đầu.

WebSocket hoặc Server-Sent Events có thể được bổ sung khi cần cập nhật trạng thái theo thời gian thực.

# 24. API SECURITY REQUIREMENTS

- Xác thực các endpoint riêng tư.
- Phân quyền theo workspace và project.
- Kiểm tra input.
- Rate limiting.
- HTTPS trong production.
- Không trả secret về frontend.
- Kiểm soát CORS.
- Chống truy cập trái phép vào tài nguyên.
- Ghi audit log đối với thao tác quan trọng.
- Có cơ chế xử lý lỗi an toàn.

# 25. API TESTING

Các loại kiểm thử:

1. Endpoint Testing.
2. Authentication Testing.
3. Authorization Testing.
4. Request Validation Testing.
5. Response Validation Testing.
6. Error Handling Testing.
7. Integration Testing.
8. Rate Limiting Testing.
9. Security Testing.
10. Performance Testing.

Backend sử dụng Pytest và các công cụ kiểm thử API phù hợp.

# 26. API VERSIONING

API sử dụng phiên bản trong URL.

Ví dụ:

```text
/api/v1/
/api/v2/
```

Khi có thay đổi không tương thích ngược, cần đánh giá và tạo phiên bản API mới phù hợp.

Các thay đổi tương thích ngược có thể được bổ sung trong cùng phiên bản theo quy trình kiểm soát.

# 27. API ACCEPTANCE CRITERIA

API được xem là đáp ứng đặc tả khi:

1. Endpoint được định nghĩa rõ ràng.
2. Request và response có cấu trúc thống nhất.
3. Có xác thực và phân quyền.
4. Có kiểm tra dữ liệu đầu vào.
5. Có xử lý lỗi.
6. Có quản lý tác vụ bất đồng bộ.
7. Có tài liệu OpenAPI.
8. Có kiểm thử API.
9. Không làm lộ thông tin nhạy cảm.
10. Có khả năng mở rộng và bảo trì.

# 28. IMPLEMENTATION STATUS

Các endpoint trong tài liệu này là thiết kế dự kiến, ngoại trừ các endpoint foundation được liệt kê dưới đây.

### Foundation endpoints hiện có trong mã nguồn

| Method | Full path | Trạng thái |
|---|---|---|
| GET | /health | Implemented; chưa có database check |
| GET | /ready | Implemented; chỉ kiểm tra process readiness |
| GET | /version | Implemented |
| GET | /api/v1/system/status | Implemented |

Các endpoint còn lại vẫn là Planned cho đến khi có mã nguồn và kiểm thử tương ứng.

Khi triển khai, mỗi endpoint phải được cập nhật trạng thái:

- Planned.
- In Development.
- Implemented.
- Tested.
- Deprecated.

Không được xem endpoint là đã hoạt động nếu chưa có mã nguồn, kiểm thử và xác nhận thực tế.

# 29. KẾT LUẬN

API Specification xác định tiêu chuẩn giao tiếp giữa các thành phần trong Rico AI.

Việc xây dựng API thống nhất giúp frontend, backend, AI Agent và hệ thống tri thức có thể phát triển độc lập nhưng vẫn đảm bảo khả năng tích hợp.

Tài liệu này là cơ sở để triển khai API bằng FastAPI và kết nối với giao diện React/TypeScript trong các giai đoạn tiếp theo.

---

**KẾT THÚC TÀI LIỆU**

*Rico AI – API Specification v1.0.0*
