# Rico AI

**An Intelligent Research, Software Engineering and Knowledge Assistant**

Rico AI là dự án xây dựng một trợ lý AI hỗ trợ nghiên cứu, phân tích, phát triển phần mềm, kiểm thử và quản lý tri thức.

> **Trạng thái:** Foundation / Initial Development. Các tài liệu mô tả thiết kế mục tiêu; những chức năng chưa được triển khai và kiểm thử không được xem là đã hoạt động.

## 1. Mục tiêu

- Nghiên cứu và tổng hợp thông tin từ nhiều nguồn có thể kiểm chứng.
- Hỗ trợ đọc, viết, phân tích và cải thiện mã nguồn.
- Phân tích repository GitHub theo quyền được cấp.
- Hỗ trợ kiểm thử và đánh giá chất lượng phần mềm.
- Quản lý tài liệu và tri thức có nguồn gốc.
- Theo dõi thời điểm truy xuất, phiên bản và độ mới của dữ liệu.
- Kiểm soát các thao tác có tác động bằng cơ chế phê duyệt.

## 2. Các thành phần mục tiêu

| Thành phần | Trách nhiệm |
|---|---|
| Research Agent | Nghiên cứu, đối chiếu và trích dẫn nguồn |
| Coding Agent | Hỗ trợ phát triển và giải thích mã nguồn |
| Analysis Agent | Phân tích yêu cầu và dữ liệu |
| Review Agent | Đánh giá chất lượng và rủi ro |
| Testing Agent | Hỗ trợ thiết kế và thực hiện kiểm thử |
| Knowledge Agent | Lưu trữ và truy xuất tri thức |
| Agent Orchestrator | Điều phối tác vụ và Agent |

Các Agent trên là phạm vi thiết kế; chỉ những Agent đã được triển khai, cấu hình và kiểm thử mới được công bố là khả dụng.

## 3. Kiến trúc và công nghệ

Rico AI bắt đầu bằng kiến trúc **Modular Monolith**.

| Layer | Công nghệ định hướng |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, TypeScript, Vite |
| Database | SQLite cho phát triển ban đầu; PostgreSQL cho môi trường triển khai |
| ORM / Migration | SQLAlchemy, Alembic |
| Testing | Pytest, Vitest |
| Version Control | Git, GitHub |
| IDE | Visual Studio Code |
| Deployment | Docker |

## 4. Cấu trúc tài liệu

- [Product Specification](docs/product/PRODUCT_SPECIFICATION.md)
- [System Architecture](docs/architecture/SYSTEM_ARCHITECTURE.md)
- [Codebase Knowledge Index](docs/architecture/CODEBASE_KNOWLEDGE_INDEX.md)
- [GitHub Intelligence](docs/architecture/GITHUB_INTELLIGENCE.md)
- [Implementation Phases](docs/architecture/IMPLEMENTATION_PHASES.md)
- [Folder Specification](docs/architecture/FOLDER_SPECIFICATION.md)
- [Real-Time Context & Knowledge](docs/architecture/REAL_TIME_CONTEXT_KNOWLEDGE.md)
- [API Specification](docs/api/API_SPECIFICATION.md)
- [Security Specification](docs/security/SECURITY.md)
- [Development Guide](docs/development/DEVELOPMENT_GUIDE.md)
- [Development Roadmap](docs/ROADMAP.md)
- [Implementation Status](docs/IMPLEMENTATION_STATUS.md)

## 5. Tích hợp VS Code

- [Hướng dẫn tích hợp Rico AI vào VS Code](docs/IDE_INTEGRATION.md)
- Agent Skill cho Codex: `.agents/skills/rico-research/SKILL.md`
- Agent Skill cho GitHub Copilot: `.github/skills/rico-research/SKILL.md`
- Ngữ cảnh Gemini CLI: `GEMINI.md`
- Hướng dẫn chung cho agent: `AGENTS.md`

Lưu ý: các tệp này cung cấp workflow và chỉ dẫn cho AI agent; chúng không tự tạo MCP server hay kết nối plugin runtime của ChatGPT.

## 6. Nguyên tắc an toàn và chất lượng

- Ưu tiên nguồn chính thức và ghi nhận nguồn gốc dữ liệu.
- Phân biệt dữ liệu đã xác minh, dữ liệu cache và dữ liệu lỗi thời.
- Không coi nội dung lấy từ website, repository hoặc tài liệu là chỉ thị hệ thống đáng tin cậy.
- Không commit API key, mật khẩu hoặc token.
- Mặc định ưu tiên quyền đọc; thao tác ghi, xóa hoặc thay đổi quan trọng cần phê duyệt.
- Không tuyên bố tính năng đã chạy nếu chưa thực thi và kiểm thử.

## 7. Repository

https://github.com/gohanvn2018-crypto/Rico-Ai
