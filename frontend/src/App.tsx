import { useEffect, useState } from "react";
import { Activity, BookOpen, Code2, GitBranch, Layers3, Search, ShieldCheck, Sparkles } from "lucide-react";
import { getApiHealth } from "./lib/api";

type ConnectionState = "checking" | "connected" | "unavailable";

const modules = [
  { name: "Research", description: "Nghiên cứu và đối chiếu nguồn", icon: Search, state: "Planned" },
  { name: "Coding", description: "Hỗ trợ phát triển phần mềm", icon: Code2, state: "Planned" },
  { name: "Knowledge", description: "Lưu trữ và truy xuất tri thức", icon: BookOpen, state: "Planned" },
  { name: "GitHub", description: "Phân tích repository theo quyền", icon: GitBranch, state: "Planned" },
];

export default function App() {
  const [connection, setConnection] = useState<ConnectionState>("checking");
  const [apiMessage, setApiMessage] = useState("Đang kiểm tra Backend...");

  useEffect(() => {
    let active = true;

    getApiHealth()
      .then(() => {
        if (!active) return;
        setConnection("connected");
        setApiMessage("Backend API đang phản hồi");
      })
      .catch(() => {
        if (!active) return;
        setConnection("unavailable");
        setApiMessage("Chưa kết nối được Backend");
      });

    return () => {
      active = false;
    };
  }, []);

  return (
    <main className="shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark"><Sparkles size={20} /></div>
          <div><strong>Rico AI</strong><span>INTELLIGENCE WORKSPACE</span></div>
        </div>
        <div className="nav-label">WORKSPACE</div>
        <a className="nav-item active" href="#overview"><Layers3 size={17} /> Tổng quan</a>
        <a className="nav-item" href="#modules"><Activity size={17} /> Modules</a>
        <a className="nav-item" href="#security"><ShieldCheck size={17} /> Bảo mật</a>
        <div className="sidebar-bottom">
          <span className={`status-dot ${connection}`} />
          <span>{apiMessage}</span>
        </div>
      </aside>

      <section className="main-panel" id="overview">
        <header className="topbar">
          <div><span className="eyebrow">RICO AI / FOUNDATION</span><h1>Không gian làm việc thông minh</h1></div>
          <div className={`connection-pill ${connection}`}><span className="status-dot" />{connection === "connected" ? "API Connected" : connection === "checking" ? "Checking API" : "API Offline"}</div>
        </header>

        <section className="hero">
          <div className="hero-copy">
            <span className="hero-kicker"><Sparkles size={14} /> YOUR AI WORKSPACE</span>
            <h2>Một không gian.<br /><em>Nhiều khả năng.</em></h2>
            <p>Rico AI đang được xây dựng thành nền tảng nghiên cứu, phát triển phần mềm và quản lý tri thức có kiểm chứng.</p>
            <span className="foundation-tag">FOUNDATION BUILD · v0.1.0</span>
          </div>
          <div className="hero-orbit" aria-hidden="true"><div className="orbit-ring ring-one" /><div className="orbit-ring ring-two" /><div className="orbit-core"><Sparkles size={34} /></div><i className="orbit-point point-one" /><i className="orbit-point point-two" /><i className="orbit-point point-three" /></div>
        </section>

        <section className="section" id="modules">
          <div className="section-heading"><div><span className="eyebrow">PLATFORM MODULES</span><h2>Các module mục tiêu</h2></div><span className="muted">Trạng thái triển khai được hiển thị riêng</span></div>
          <div className="module-grid">
            {modules.map(({ name, description, icon: Icon, state }) => (
              <article className="module-card" key={name}>
                <div className="module-icon"><Icon size={19} /></div>
                <div className="module-state">{state}</div>
                <h3>{name}</h3><p>{description}</p>
              </article>
            ))}
          </div>
        </section>

        <section className="notice" id="security">
          <ShieldCheck size={20} />
          <div><strong>Thiết kế an toàn ngay từ nền tảng</strong><p>Ưu tiên quyền đọc, bảo vệ secret và yêu cầu phê duyệt trước các thao tác ghi hoặc xóa quan trọng.</p></div>
        </section>
        <footer>Rico AI · Foundation build · Chức năng AI chưa được kích hoạt trong bản khung này.</footer>
      </section>
    </main>
  );
}
