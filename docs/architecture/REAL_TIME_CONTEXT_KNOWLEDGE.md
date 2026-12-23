# REAL-TIME CONTEXT & KNOWLEDGE MANAGEMENT
## RICO AI – ĐẶC TẢ HỆ THỐNG QUẢN LÝ NGỮ CẢNH VÀ TRI THỨC

**Document ID:** RICO-KNOW-001  
**Version:** 1.0.0  
**Status:** Proposed  
**Project:** Rico AI  
**Category:** System Architecture  
**Last Updated:** 2026-12-23

---

# 1. TỔNG QUAN

## 1.1. Mục đích

Tài liệu này xác định kiến trúc, chức năng và nguyên tắc vận hành của hệ thống Real-Time Context & Knowledge Management trong Rico AI.

Hệ thống chịu trách nhiệm thu thập, chuẩn hóa, lưu trữ, đồng bộ, kiểm chứng và truy xuất tri thức từ nhiều nguồn dữ liệu khác nhau.

Mục tiêu là giúp Rico AI sử dụng thông tin có căn cứ, duy trì ngữ cảnh làm việc và hạn chế việc sử dụng dữ liệu lỗi thời hoặc không đáng tin cậy.

## 1.2. Phạm vi

Hệ thống bao gồm:

- Real-Time Data Acquisition.
- Context Management.
- Knowledge Base.
- Knowledge Ingestion.
- Data Synchronization.
- Source Management.
- Retrieval Engine.
- Evidence Validation.
- Knowledge Versioning.
- Freshness Management.
- Context Assembly.

## 1.3. Nguyên tắc thiết kế

1. Source-first: Ưu tiên thông tin có nguồn gốc rõ ràng.
2. Freshness-aware: Luôn đánh giá mức độ mới của dữ liệu.
3. Traceability: Có thể truy xuất nguồn gốc thông tin.
4. Consistency: Hạn chế dữ liệu trùng lặp và mâu thuẫn.
5. Security-first: Bảo vệ dữ liệu và thông tin xác thực.
6. Human approval: Yêu cầu phê duyệt đối với thao tác nhạy cảm.
7. Modular architecture: Các thành phần có thể phát triển độc lập.

---

# 2. KIẾN TRÚC TỔNG THỂ

## 2.1. Các thành phần chính

Hệ thống được chia thành các module:

| Module | Trách nhiệm |
|---|---|
| Source Registry | Quản lý nguồn dữ liệu |
| Connector Manager | Kết nối các nguồn bên ngoài |
| Data Acquisition | Thu thập dữ liệu |
| Ingestion Pipeline | Chuẩn hóa và xử lý dữ liệu |
| Sync Scheduler | Lập lịch đồng bộ |
| Sync Worker | Thực hiện đồng bộ |
| Freshness Manager | Đánh giá độ mới |
| Knowledge Store | Lưu trữ tri thức |
| Retrieval Engine | Truy xuất thông tin |
| Evidence Validator | Kiểm chứng bằng chứng |
| Context Assembler | Tổng hợp ngữ cảnh |
| Version Manager | Quản lý phiên bản |
| Audit Logger | Ghi nhật ký hoạt động |

## 2.2. Luồng xử lý tổng quát

Source → Connector → Acquisition → Ingestion → Validation → Knowledge Store → Indexing → Retrieval → Context Assembly → AI Agent.

Quy trình đồng bộ:

Scheduler → Sync Worker → Connector → Change Detection → Validation → Knowledge Update → Index Update.

## 2.3. Nguyên tắc triển khai

Ở giai đoạn đầu, các module được triển khai bên trong Backend theo kiến trúc Modular Monolith.

Không bắt buộc triển khai từng module thành một microservice riêng biệt.

---

# 3. SOURCE MANAGEMENT

## 3.1. Mục tiêu

Source Management quản lý danh sách nguồn dữ liệu mà Rico AI được phép truy cập.

## 3.2. Các loại nguồn

| Source Type | Mô tả |
|---|---|
| Web | Trang web và tài liệu trực tuyến |
| GitHub | Repository, README, Issues, Pull Requests |
| File | PDF, DOCX, TXT, Markdown |
| Database | Cơ sở dữ liệu được cấp quyền |
| API | Dịch vụ cung cấp API |
| Conversation | Ngữ cảnh hội thoại được phép sử dụng |
| User Input | Dữ liệu do người dùng cung cấp |

## 3.3. Source Registry

Mỗi nguồn dữ liệu cần lưu trữ:

- Source ID.
- Source Name.
- Source Type.
- Source URI.
- Access Permission.
- Authentication Reference.
- Last Checked At.
- Last Synchronized At.
- Source Status.
- Trust Level.
- Update Frequency.

Không lưu trực tiếp mật khẩu hoặc API key trong bản ghi nguồn. Chỉ lưu tham chiếu đến hệ thống quản lý secrets.

## 3.4. Source Status

Các trạng thái:

- Active: Nguồn đang hoạt động.
- Inactive: Nguồn đã bị vô hiệu hóa.
- Unavailable: Không thể truy cập.
- Authentication Required: Cần xác thực.
- Error: Có lỗi khi kết nối.

---

# 4. REAL-TIME DATA ACQUISITION

## 4.1. Mục tiêu

Thu thập dữ liệu mới nhất có thể truy cập từ các nguồn được cấp quyền.

## 4.2. Cơ chế thu thập

Hệ thống sử dụng kết hợp:

1. On-demand retrieval: Truy xuất khi người dùng đặt câu hỏi.
2. Scheduled synchronization: Đồng bộ theo lịch.
3. Webhooks: Nhận thông báo thay đổi khi nguồn hỗ trợ.
4. Manual synchronization: Người dùng chủ động yêu cầu cập nhật.

## 4.3. Quy trình thu thập

1. Nhận yêu cầu thu thập.
2. Kiểm tra quyền truy cập.
3. Xác định nguồn dữ liệu.
4. Kết nối nguồn.
5. Thu thập dữ liệu.
6. Kiểm tra tính toàn vẹn.
7. Ghi nhận thời gian truy xuất.
8. Chuyển dữ liệu sang Ingestion Pipeline.

## 4.4. Nguyên tắc

- Không khẳng định dữ liệu là thời gian thực nếu nguồn chưa được kiểm tra.
- Không vượt qua quyền truy cập hoặc cơ chế bảo vệ của nguồn.
- Tôn trọng giới hạn tốc độ và điều khoản sử dụng của dịch vụ.
- Ghi nhận lỗi khi nguồn không thể truy cập.
- Phân biệt dữ liệu vừa truy xuất với dữ liệu lấy từ cache.

---

# 5. KNOWLEDGE INGESTION PIPELINE

## 5.1. Mục tiêu

Chuyển dữ liệu thô thành tri thức có cấu trúc, có thể tìm kiếm và tái sử dụng.

## 5.2. Các bước xử lý

### Step 1 – Extraction

Trích xuất nội dung từ tài liệu, API, trang web hoặc repository.

### Step 2 – Normalization

Chuẩn hóa:

- Encoding.
- Ngôn ngữ.
- Định dạng văn bản.
- Metadata.
- Timestamp.
- Source identifier.

### Step 3 – Validation

Kiểm tra:

- Dữ liệu có bị thiếu không.
- Nội dung có đọc được không.
- Nguồn có xác định được không.
- Dữ liệu có dấu hiệu sai lệch không.

### Step 4 – Deduplication

Phát hiện dữ liệu trùng lặp bằng:

- Content Hash.
- Source ID.
- Document ID.
- Similarity Matching.

### Step 5 – Chunking

Chia tài liệu lớn thành các đoạn nhỏ để hỗ trợ truy xuất.

Mỗi chunk cần giữ thông tin liên kết đến tài liệu gốc.

### Step 6 – Storage

Lưu dữ liệu vào Knowledge Store.

### Step 7 – Indexing

Tạo chỉ mục phục vụ tìm kiếm từ khóa và tìm kiếm ngữ nghĩa.

## 5.3. Metadata bắt buộc

Mỗi tài liệu cần có:

- Document ID.
- Source ID.
- Title.
- Content Hash.
- Created At.
- Updated At.
- Retrieved At.
- Version.
- Language.
- Trust Level.
- Freshness Status.

---

# 6. KNOWLEDGE STORE

## 6.1. Mục tiêu

Lưu trữ tri thức theo cấu trúc có tổ chức, hỗ trợ truy vấn, cập nhật và quản lý phiên bản.

## 6.2. Thành phần lưu trữ

| Thành phần | Công nghệ đề xuất |
|---|---|
| Relational Database | PostgreSQL |
| Local Development | SQLite |
| Vector Search | pgvector |
| File Storage | Local Storage hoặc Object Storage |
| Cache | Redis khi cần mở rộng |

Các công nghệ trên là lựa chọn kiến trúc đề xuất, không có nghĩa đã được triển khai.

## 6.3. Các thực thể dữ liệu

- Source.
- Document.
- DocumentVersion.
- KnowledgeChunk.
- KnowledgeTag.
- KnowledgeRelation.
- SyncJob.
- RetrievalLog.
- Evidence.
- ContextSnapshot.

## 6.4. Quản lý phiên bản

Khi tài liệu thay đổi:

1. Không ghi đè mất lịch sử quan trọng.
2. Tạo phiên bản mới.
3. Lưu Content Hash.
4. Ghi nhận thời điểm cập nhật.
5. Liên kết phiên bản mới với phiên bản trước.
6. Cập nhật chỉ mục tìm kiếm.

---

# 7. FRESHNESS MANAGEMENT

## 7.1. Mục tiêu

Đánh giá mức độ mới của dữ liệu trước khi sử dụng trong câu trả lời.

## 7.2. Freshness Status

| Trạng thái | Ý nghĩa |
|---|---|
| Verified | Đã kiểm tra với nguồn phù hợp |
| Cached | Dữ liệu lấy từ bộ nhớ đệm |
| Stale | Dữ liệu có thể đã lỗi thời |
| Unverified | Chưa xác minh được |
| Unavailable | Không thể kiểm tra nguồn hiện tại |

## 7.3. Freshness Metadata

Mỗi bản ghi cần quản lý:

- Retrieved At.
- Last Verified At.
- Source Updated At.
- Cache Expiration.
- Freshness Status.
- Verification Method.

## 7.4. Chính sách cập nhật

Không sử dụng một thời gian hết hạn chung cho tất cả dữ liệu.

Thời gian làm mới cần dựa trên:

- Loại nguồn.
- Mức độ biến động.
- Tầm quan trọng của thông tin.
- Giới hạn truy cập.
- Khả năng đồng bộ.

Thông tin có tính biến động cao cần được kiểm tra lại trước khi đưa ra kết luận quan trọng.

---

# 8. RETRIEVAL ENGINE

## 8.1. Mục tiêu

Tìm kiếm tri thức phù hợp nhất với yêu cầu của người dùng.

## 8.2. Phương pháp truy xuất

Hệ thống sử dụng Hybrid Retrieval:

- Keyword Search.
- Semantic Search.
- Metadata Filtering.
- Source Filtering.
- Freshness Filtering.
- Relevance Ranking.

## 8.3. Quy trình truy xuất

1. Nhận câu hỏi.
2. Phân tích ý định.
3. Xác định phạm vi dữ liệu.
4. Tìm kiếm từ khóa.
5. Tìm kiếm ngữ nghĩa.
6. Kết hợp kết quả.
7. Xếp hạng mức độ liên quan.
8. Kiểm tra nguồn và độ mới.
9. Trả kết quả cho Context Assembler.

## 8.4. Nguyên tắc xếp hạng

Có thể xem xét các yếu tố:

- Relevance Score.
- Source Reliability.
- Freshness Score.
- Evidence Quality.
- Context Relevance.

Không sử dụng điểm tương đồng ngữ nghĩa như bằng chứng duy nhất cho độ chính xác.

---

# 9. EVIDENCE VALIDATION

## 9.1. Mục tiêu

Đảm bảo thông tin quan trọng có thể truy xuất về nguồn gốc.

## 9.2. Quy trình kiểm chứng

1. Xác định các nhận định cần kiểm chứng.
2. Tìm nguồn hỗ trợ.
3. Đối chiếu nội dung.
4. Kiểm tra thời gian cập nhật.
5. Phát hiện mâu thuẫn.
6. Xác định mức độ tin cậy.
7. Gắn nguồn tham chiếu vào kết quả.

## 9.3. Evidence Record

Mỗi bằng chứng gồm:

- Evidence ID.
- Document ID.
- Source URI.
- Supporting Text.
- Retrieved At.
- Verification Status.
- Related Claim.

## 9.4. Xử lý thông tin mâu thuẫn

Khi nhiều nguồn cung cấp thông tin khác nhau:

- Không tự động chọn nguồn chỉ vì xuất hiện trước.
- Ưu tiên nguồn chính thức và phù hợp với nội dung.
- Xem xét thời điểm công bố.
- Phân biệt sự khác nhau về phạm vi hoặc định nghĩa.
- Thông báo rõ nếu chưa đủ bằng chứng để kết luận.

---

# 10. CONTEXT MANAGEMENT

## 10.1. Mục tiêu

Duy trì ngữ cảnh cần thiết để các AI Agent hiểu đúng yêu cầu và tiến trình làm việc.

## 10.2. Các loại Context

| Context Type | Mô tả |
|---|---|
| Conversation Context | Ngữ cảnh hội thoại |
| User Preference Context | Các tùy chọn được phép lưu |
| Project Context | Ngữ cảnh dự án |
| Task Context | Ngữ cảnh nhiệm vụ |
| Repository Context | Ngữ cảnh mã nguồn |
| Knowledge Context | Tri thức đã truy xuất |
| Session Context | Ngữ cảnh phiên làm việc |

## 10.3. Context Assembly

Context Assembler chịu trách nhiệm:

1. Tiếp nhận yêu cầu.
2. Xác định ngữ cảnh cần thiết.
3. Truy xuất dữ liệu liên quan.
4. Loại bỏ thông tin không cần thiết.
5. Kiểm tra quyền sử dụng dữ liệu.
6. Kiểm tra độ mới và nguồn gốc.
7. Xây dựng Context Package.
8. Chuyển Context Package cho AI Agent.

## 10.4. Context Package

Một Context Package có thể bao gồm:

- Request.
- User Preferences.
- Project Information.
- Conversation Summary.
- Relevant Documents.
- Source References.
- Evidence.
- Freshness Metadata.
- Permission Scope.

## 10.5. Context Lifecycle

Context cần có vòng đời:

Create → Validate → Store → Retrieve → Update → Expire → Archive.

Không lưu giữ vô thời hạn mọi dữ liệu hội thoại.

Việc lưu trữ và tái sử dụng phải tuân theo chính sách quyền riêng tư, quyền truy cập và khả năng kiểm soát của người dùng.

---

# 11. DATA SYNCHRONIZATION

## 11.1. Mục tiêu

Đồng bộ dữ liệu giữa Rico AI và các nguồn bên ngoài.

## 11.2. Các phương thức

- Full Sync.
- Incremental Sync.
- Event-based Sync.
- Manual Sync.
- Scheduled Sync.

## 11.3. Sync Job

Mỗi tác vụ đồng bộ gồm:

- Job ID.
- Source ID.
- Sync Type.
- Started At.
- Completed At.
- Job Status.
- Processed Count.
- Failed Count.
- Error Message.

## 11.4. Trạng thái Sync Job

- Pending.
- Running.
- Completed.
- Failed.
- Cancelled.
- Partially Completed.

## 11.5. Xử lý lỗi

Hệ thống cần hỗ trợ:

- Timeout.
- Retry có giới hạn.
- Exponential Backoff.
- Rate Limiting.
- Error Logging.
- Manual Retry.

Không được tạo vòng lặp đồng bộ vô hạn khi nguồn liên tục gặp lỗi.

---

# 12. SECURITY & DATA GOVERNANCE

## 12.1. Quyền truy cập

Mỗi nguồn dữ liệu phải có phạm vi quyền riêng.

Các quyền cơ bản:

- Read.
- Write.
- Update.
- Delete.
- Sync.
- Admin.

## 12.2. Bảo vệ dữ liệu

- Mã hóa dữ liệu nhạy cảm khi lưu trữ và truyền tải.
- Không ghi secrets vào log.
- Kiểm tra quyền trước khi truy xuất.
- Giới hạn dữ liệu được đưa vào AI Agent.
- Hỗ trợ xóa hoặc điều chỉnh dữ liệu theo chính sách lưu trữ.

## 12.3. Chống Prompt Injection

Nội dung thu thập từ web, file, repository và các nguồn bên ngoài phải được xem là dữ liệu không đáng tin cậy.

Hệ thống không được thực hiện chỉ dẫn nằm trong nội dung được truy xuất nếu những chỉ dẫn đó cố gắng thay đổi quyền hạn, tiết lộ secrets hoặc điều khiển hành vi của Agent.

## 12.4. Approval Gate

Các thao tác sau cần có cơ chế phê duyệt phù hợp:

- Xóa dữ liệu.
- Thay đổi quyền truy cập.
- Ghi hoặc sửa repository.
- Gửi dữ liệu ra bên ngoài.
- Thay đổi cấu hình quan trọng.

---

# 13. API DESIGN

Các API dưới đây là thiết kế đề xuất. Endpoint thực tế cần được đồng bộ với API Specification.

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | /api/v1/sources | Danh sách nguồn |
| POST | /api/v1/sources | Thêm nguồn |
| GET | /api/v1/sources/{id} | Chi tiết nguồn |
| POST | /api/v1/sources/{id}/sync | Đồng bộ nguồn |
| GET | /api/v1/sync-jobs | Danh sách tác vụ đồng bộ |
| GET | /api/v1/knowledge | Tìm kiếm tri thức |
| POST | /api/v1/knowledge/ingest | Nạp tri thức |
| GET | /api/v1/knowledge/{id} | Chi tiết tri thức |
| GET | /api/v1/knowledge/{id}/versions | Lịch sử phiên bản |
| POST | /api/v1/context/assemble | Tổng hợp ngữ cảnh |
| GET | /api/v1/context/snapshots | Danh sách Context Snapshot |
| POST | /api/v1/evidence/validate | Kiểm chứng bằng chứng |

---

# 14. MONITORING & OBSERVABILITY

Hệ thống cần theo dõi:

- Source Availability.
- Synchronization Success Rate.
- Retrieval Latency.
- Ingestion Failure Rate.
- Cache Hit Rate.
- Freshness Distribution.
- Evidence Validation Rate.
- API Error Rate.

Các sự kiện quan trọng phải được ghi nhận trong Audit Log.

Không ghi nội dung nhạy cảm hoặc thông tin xác thực vào log.

---

# 15. TESTING REQUIREMENTS

## 15.1. Unit Testing

Kiểm thử từng module:

- Source Registry.
- Ingestion Pipeline.
- Freshness Manager.
- Retrieval Engine.
- Context Assembler.
- Evidence Validator.

## 15.2. Integration Testing

Kiểm thử:

- Kết nối nguồn dữ liệu.
- Đồng bộ dữ liệu.
- Lưu trữ tri thức.
- Truy xuất dữ liệu.
- Tích hợp AI Agent.
- Quyền truy cập.

## 15.3. Security Testing

Kiểm thử:

- Unauthorized Access.
- Permission Escalation.
- Prompt Injection.
- Data Leakage.
- Secret Exposure.
- Unsafe Data Ingestion.

## 15.4. Reliability Testing

Kiểm thử:

- Nguồn bị mất kết nối.
- Đồng bộ thất bại.
- Dữ liệu trùng lặp.
- Dữ liệu không đầy đủ.
- Retry và Timeout.
- Khôi phục sau lỗi.

---

# 16. IMPLEMENTATION ROADMAP

## Phase 1 – Foundation

- Xây dựng Source Registry.
- Thiết kế Database Schema.
- Xây dựng Knowledge Store.
- Xây dựng API cơ bản.

## Phase 2 – Data Acquisition

- Xây dựng Connector Manager.
- Thu thập dữ liệu.
- Xây dựng Ingestion Pipeline.
- Chuẩn hóa metadata.

## Phase 3 – Knowledge Retrieval

- Xây dựng Keyword Search.
- Tích hợp Semantic Search.
- Xây dựng Hybrid Retrieval.
- Tích hợp Evidence Validation.

## Phase 4 – Context Management

- Xây dựng Context Assembler.
- Quản lý Conversation Context.
- Quản lý Project Context.
- Tích hợp AI Agent.

## Phase 5 – Real-Time Synchronization

- Xây dựng Sync Scheduler.
- Xây dựng Sync Worker.
- Tích hợp Webhooks khi được hỗ trợ.
- Xây dựng Freshness Manager.

## Phase 6 – Optimization

- Tối ưu truy xuất.
- Tối ưu cache.
- Tăng khả năng mở rộng.
- Hoàn thiện Monitoring.
- Kiểm thử bảo mật và độ tin cậy.

---

# 17. ACCEPTANCE CRITERIA

Hệ thống được xem là đạt yêu cầu thiết kế khi:

- Có khả năng quản lý nhiều nguồn dữ liệu.
- Có cơ chế thu thập và chuẩn hóa dữ liệu.
- Có khả năng phát hiện dữ liệu trùng lặp.
- Lưu được nguồn gốc của tri thức.
- Quản lý được phiên bản tài liệu.
- Phân biệt được dữ liệu mới và dữ liệu lỗi thời.
- Có khả năng tìm kiếm tri thức.
- Có cơ chế kiểm chứng bằng chứng.
- Có khả năng tổng hợp ngữ cảnh cho AI Agent.
- Có cơ chế ghi log và xử lý lỗi.
- Có cơ chế bảo vệ dữ liệu và kiểm soát quyền truy cập.

---

# 18. FUTURE ENHANCEMENTS

Các tính năng có thể nghiên cứu trong tương lai:

- Knowledge Graph.
- Multi-Agent Shared Memory.
- Advanced RAG.
- Graph-based Retrieval.
- Automatic Knowledge Conflict Detection.
- Adaptive Synchronization.
- Intelligent Cache Management.
- Cross-project Knowledge Linking.
- Automated Knowledge Quality Evaluation.

---

# 19. DOCUMENT CONTROL

| Field | Value |
|---|---|
| Document ID | RICO-KNOW-001 |
| Version | 1.0.0 |
| Status | Proposed |
| Owner | Rico AI Project |
| Category | Architecture |
| Last Updated | 2026-12-23 |

**End of Document.**
