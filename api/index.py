"""
Luqi Dong - Professional Portfolio Website
Modern, Enterprise-Grade Design with Bilingual Support
Deployed on Vercel Serverless
"""

from flask import Flask, render_template_string, request

app = Flask(__name__)
app.config["SECRET_KEY"] = "prod-secret-key-vercel"

# Enhanced Bilingual Content Data Structure
PROFILE = {
    "name": "Luqi Dong",
    "title_en": "PhD Researcher | LLM Engineer | Data Scientist",
    "title_zh": "博士研究员 | 大模型工程师 | 数据科学家",
    "location": "Enschede, Netherlands",
    "email": "l.rockydong@outlook.com",
    "phone": "+31-616667937",
    "linkedin": "https://linkedin.com/in/luqi-dong",
    "github": "https://github.com/rockyistt",
}

PROFILE_BIO = {
    "en": """LLM Engineering Consultant and AI Solutions Engineer with a PhD background, specialized in large language models, spatial intelligence, and scalable AI systems. Experienced in end-to-end LLM pipelines, including instruction data generation, LoRA/PEFT optimization, and Retrieval-Augmented Generation (RAG). Currently delivering production-grade AI solutions at Accenture while pursuing doctoral research on mobility behavior modeling and urban accessibility.""",
    "zh": """拥有PhD背景的大模型工程咨询师和AI解决方案工程师，专注于生成式AI、大语言模型和可扩展AI系统的设计与落地。具有端到端LLM应用管道开发经验，涵盖指令微调、LoRA/PEFT优化和检索增强生成(RAG)等关键技术。目前在埃森哲担任实习生同时从事博士研究，专注于共享出行用户行为建模与城市可达性研究。"""
}

EXPERTISE = {
    "en": [
        {"category": "LLM & AI Engineering", "skills": ["Fine-tuning (LoRA, PEFT)", "RAG Systems", "Instruction Data Engineering", "Hugging Face", "PyTorch", "CodeLlama-7B"]},
        {"category": "Data Science & ML", "skills": ["Latent Class Models", "Discrete Choice Modeling", "Causal Inference", "A/B Testing", "Statistical Analysis", "Neural Networks"]},
        {"category": "Spatial Intelligence & GIS", "skills": ["GPS Trajectory Analysis", "POI Modeling", "Urban Accessibility", "GeoPandas", "Spatial Indexing", "ArcGIS"]},
        {"category": "Data Engineering", "skills": ["Big Data Processing (136GB+)", "ETL Pipelines", "Data Quality Framework", "Python", "SQL", "Git"]},
        {"category": "Analytics & Visualization", "skills": ["Power BI (Interactive Dashboards)", "Data Storytelling", "Statistical Inference", "API Integration"]},
        {"category": "Soft Skills", "skills": ["Cross-functional Leadership", "Research Design", "Technical Writing", "Mentoring", "Problem Solving"]}
    ],
    "zh": [
        {"category": "大语言模型与AI工程", "skills": ["微调 (LoRA/PEFT)", "RAG系统", "指令数据工程", "Hugging Face", "PyTorch", "CodeLlama-7B"]},
        {"category": "数据科学与机器学习", "skills": ["潜类模型", "离散选择模型", "因果推断", "A/B测试", "统计分析", "神经网络"]},
        {"category": "空间智能与GIS", "skills": ["GPS轨迹分析", "POI建模", "城市可达性", "GeoPandas", "空间索引", "ArcGIS"]},
        {"category": "数据工程", "skills": ["大数据处理 (136GB+)", "ETL管道", "数据质量框架", "Python", "SQL", "Git"]},
        {"category": "分析与可视化", "skills": ["Power BI 仪表板", "数据叙事", "统计推断", "API集成"]},
        {"category": "软技能", "skills": ["跨职能领导", "研究设计", "技术写作", "导师指导", "问题求解"]}
    ]
}

EXPERIENCES = {
    "en": [
        {
            "title": "AI/LLM Test Automation & Insight Extraction",
            "company": "Accenture NL | Industry X Division",
            "period": "Nov 2025 - Present",
            "location": "Netherlands",
            "highlights": [
                "Designed and delivered end-to-end LLM-driven automation solution replacing manual GIS test authoring",
                "Built two-stage fine-tuned CodeLlama-7B framework with LoRA/PEFT achieving 35%+ efficiency gains",
                "Engineered JSON-to-instruction pipeline converting 44,000+ raw GIS records into 863 high-quality training data",
                "Designed hybrid RAG system (dense cosine + weighted keyword) with OOD calibration for robustness",
                "Delivered production-ready solution targeting 30% reduction in validation effort for Energy & Utility clients"
            ]
        },
        {
            "title": "Shared Mobility User Behavior Modeling & Spatial Intelligence",
            "company": "University of Twente | PhD Research",
            "period": "Oct 2022 - Present",
            "location": "Netherlands",
            "highlights": [
                "Architected high-frequency web scraper harvesting 4-city geolocation data for behavioral analysis",
                "Developed Latent Class Models and Binary Logit models identifying user segments and behavioral drivers",
                "Implemented data quality framework ensuring high-fidelity inputs for advanced statistical modeling",
                "Created interactive Power BI dashboards identifying user growth opportunities through behavioral classification",
                "Analyzed socio-economic and behavioral variables forecasting usage barriers for mobility providers"
            ]
        },
        {
            "title": "Spatiotemporal Modeling of Urban Accessibility (GPS Trajectories)",
            "company": "Beijing Jiaotong University | Master Thesis",
            "period": "Sep 2020 - May 2021",
            "location": "China",
            "highlights": [
                "Engineered end-to-end data pipeline processing 136GB of Floating Car Data (GPS trajectories)",
                "Integrated trajectory datasets with POI data for spatial context enrichment",
                "Applied K-means and DBSCAN clustering discovering distinct urban accessibility zones",
                "Developed spatial accessibility models incorporating POI entropy and reliability constraints",
                "Published research in Journal of Advanced Transportation (2021)"
            ]
        }
    ],
    "zh": [
        {
            "title": "AI/LLM测试自动化与信息抽取系统",
            "company": "埃森哲 (Accenture NL) | Industry X部门",
            "period": "2025年11月 - 至今",
            "location": "荷兰",
            "highlights": [
                "主导设计并交付端到端LLM驱动的GIS自动化测试方案，取代传统人工编写流程",
                "构建基于CodeLlama-7B的两阶段微调框架，使用LoRA/PEFT技术，实现35%+效率提升",
                "开发JSON-to-instruction管道，将44000+原始GIS记录精炼为863条高质量训练数据",
                "设计混合RAG系统（密集余弦相似度+加权关键词），通过OOD校准增强鲁棒性",
                "交付产业级AI解决方案，为能源与公用事业客户减少30%验证工作量"
            ]
        },
        {
            "title": "共享微出行用户行为建模与空间智能系统",
            "company": "荷兰特温特大学 | 博士研究项目",
            "period": "2022年10月 - 至今",
            "location": "荷兰",
            "highlights": [
                "架构高频网页爬虫系统，监测4个城市共享出行地理位置数据",
                "开发潜类选择模型和二项Logit模型识别用户分群和行为驱动因素",
                "实现数据质量框架确保高保真输入用于高级统计建模",
                "创建交互式Power BI仪表板，通过行为分类识别用户增长机会",
                "分析社经学和行为学变量预测影响出行工具使用的障碍"
            ]
        },
        {
            "title": "基于GPS轨迹的城市可达性时空建模",
            "company": "北京交通大学 | 硕士论文项目",
            "period": "2020年9月 - 2021年5月",
            "location": "中国",
            "highlights": [
                "工程化设计端到端数据处理管道，高效处理136GB浮动车GPS轨迹数据",
                "集成轨迹数据与POI数据进行空间语境丰富化",
                "应用K-means和DBSCAN聚类发现不同城市可达性特征分区",
                "开发融合POI熵度与可靠性约束的空间可达性模型",
                "在《Advanced Transportation》期刊发表研究成果 (2021)"
            ]
        }
    ]
}

EDUCATION = {
    "en": [
        {"school": "University of Twente", "degree": "Ph.D.", "field": "Transport Engineering & Management", "year": "2021 - 2026", "location": "Enschede, NL"},
        {"school": "Beijing Jiaotong University", "degree": "Master", "field": "Transport Planning & Management", "year": "2018 - 2021", "location": "Beijing, CN"},
        {"school": "Chongqing Jiaotong University", "degree": "Bachelor", "field": "Transportation Engineering", "year": "2014 - 2018", "location": "Chongqing, CN"},
    ],
    "zh": [
        {"school": "荷兰特温特大学", "degree": "博士", "field": "交通工程与管理", "year": "2021 - 2026", "location": "恩斯赫德，荷兰"},
        {"school": "北京交通大学", "degree": "硕士", "field": "交通规划与管理", "year": "2018 - 2021", "location": "北京，中国"},
        {"school": "重庆交通大学", "degree": "学士", "field": "交通运输工程", "year": "2014 - 2018", "location": "重庆，中国"},
    ]
}

AWARDS = {
    "en": [
        "2nd Prize, 16th China Post-Graduate Mathematical Contest in Modeling (Dec 2019) - Top 14.5%",
        "Outstanding Graduate Award - Beijing Jiaotong University (June 2018)",
        "Merit Student Award - Chongqing Universities (March 2018) - Top 2/800",
        "National Scholarship - China (2017)",
    ],
    "zh": [
        "第16届全国研究生数学建模竞赛 二等奖 (2019年12月) - 前14.5%",
        "北京交通大学优秀毕业生奖 (2018年6月)",
        "重庆市三好学生奖 (2018年3月) - 全市前2/800",
        "国家奖学金 - 中国 (2017年)",
    ]
}

PUBLICATIONS = {
    "en": [
        {"title": "GPS Trajectory-Based Spatio-Temporal Variations of Traffic Accessibility under Public Health Emergency Consideration", "journal": "Journal of Advanced Transportation", "year": 2021, "doi": "10.1155/2021/8854451"},
        {"title": "Factors affecting the use and option choice of shared mopeds and bicycles: Evidence from Dutch metropolitan cities", "journal": "Travel Behaviour and Society", "year": 2025, "doi": "10.1016/J.TBS.2025.101204"},
    ],
    "zh": [
        {"title": "基于GPS轨迹的公共卫生应急下交通可达性时空变异研究", "journal": "国际运输高级期刊", "year": 2021, "doi": "10.1155/2021/8854451"},
        {"title": "影响共享摩托车和自行车使用选择的因素：来自荷兰大都市城市的证据", "journal": "交通行为与社会", "year": 2025, "doi": "10.1016/J.TBS.2025.101204"},
    ]
}

# Premium CSS Styles - Enterprise Design
STYLES = """
<style>
:root {
    --primary: #0066cc;
    --primary-dark: #0052a3;
    --primary-light: #e6f0ff;
    --accent: #00d4aa;
    --accent-dark: #00a884;
    --gray-50: #f9fafb;
    --gray-100: #f3f4f6;
    --gray-200: #e5e7eb;
    --gray-300: #d1d5db;
    --gray-600: #4b5563;
    --gray-700: #374151;
    --gray-900: #111827;
    --text-primary: #0f172a;
    --text-secondary: #64748b;
    --bg-primary: #ffffff;
    --border: #e2e8f0;
    --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
}

* { margin: 0; padding: 0; box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica Neue', sans-serif;
    color: var(--text-primary);
    background: var(--bg-primary);
    line-height: 1.6;
}

/* Typography */
h1 { font-size: 3.5rem; font-weight: 800; line-height: 1.2; letter-spacing: -0.02em; margin-bottom: 1rem; }
h2 { font-size: 2.2rem; font-weight: 700; line-height: 1.3; margin-bottom: 1.5rem; }
h3 { font-size: 1.3rem; font-weight: 700; margin-bottom: 0.8rem; }
h4 { font-size: 1rem; font-weight: 700; margin-bottom: 0.5rem; color: var(--primary); }

p { line-height: 1.8; color: var(--text-secondary); margin-bottom: 1rem; }

/* Container & Layout */
.container { max-width: 1280px; margin: 0 auto; padding: 0 24px; }

.wrapper { min-height: 100vh; display: flex; flex-direction: column; }

main { flex: 1; }

/* Navigation Bar */
nav {
    background: var(--bg-primary);
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    z-index: 1000;
    backdrop-filter: blur(10px);
    background-color: rgba(255, 255, 255, 0.95);
}

.nav-inner {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 72px;
    padding: 0 24px;
}

.logo {
    font-size: 1.5rem;
    font-weight: 800;
    color: var(--primary);
    text-decoration: none;
    letter-spacing: -0.5px;
}

.nav-menu {
    display: flex;
    gap: 2.5rem;
    list-style: none;
}

.nav-menu a {
    color: var(--text-secondary);
    text-decoration: none;
    font-weight: 600;
    font-size: 0.95rem;
    transition: color 0.2s;
    position: relative;
}

.nav-menu a:hover { color: var(--primary); }

.lang-toggle {
    background: var(--gray-100);
    border: 1px solid var(--border);
    padding: 0.5rem 1rem;
    border-radius: 6px;
    cursor: pointer;
    font-weight: 600;
    color: var(--primary);
    font-size: 0.85rem;
    transition: all 0.2s;
}

.lang-toggle:hover {
    background: var(--primary-light);
    border-color: var(--primary);
}

/* Hero Section */
.hero {
    padding: 6rem 24px;
    background: linear-gradient(135deg, var(--primary-light) 0%, rgba(0, 212, 170, 0.05) 100%);
}

.hero-content {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4rem;
    align-items: center;
}

.hero-text h1 {
    background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    font-size: 1.3rem;
    color: var(--text-secondary);
    margin: 1rem 0 2rem 0;
    font-weight: 500;
}

.badges-group {
    display: flex;
    gap: 1rem;
    margin: 2rem 0;
    flex-wrap: wrap;
}

.badge {
    display: inline-block;
    background: var(--primary);
    color: white;
    padding: 0.5rem 1.2rem;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.cta-buttons {
    display: flex;
    gap: 1.5rem;
    margin-top: 2.5rem;
}

.btn {
    padding: 0.75rem 1.8rem;
    border-radius: 8px;
    border: none;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.2s;
    font-size: 0.95rem;
    text-decoration: none;
    display: inline-block;
}

.btn-primary {
    background: var(--primary);
    color: white;
}

.btn-primary:hover {
    background: var(--primary-dark);
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}

.btn-secondary {
    background: transparent;
    color: var(--primary);
    border: 2px solid var(--primary);
}

.btn-secondary:hover {
    background: var(--primary-light);
}

.hero-visual {
    display: flex;
    justify-content: center;
    align-items: center;
}

.avatar-ring {
    width: 400px;
    height: 400px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 180px;
    box-shadow: 0 30px 60px rgba(0, 102, 204, 0.2);
    animation: float 6s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-20px); }
}

/* Section */
section {
    padding: 5rem 24px;
    border-bottom: 1px solid var(--border);
}

section h2 {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 3rem;
}

section h2::before {
    content: '';
    display: inline-block;
    width: 4px;
    height: 2.2rem;
    background: linear-gradient(180deg, var(--primary), var(--accent));
    border-radius: 2px;
}

/* Expertise Grid */
.expertise-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(380px, 1fr));
    gap: 2rem;
}

.expertise-card {
    background: var(--gray-50);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 2rem;
    transition: all 0.3s;
}

.expertise-card:hover {
    border-color: var(--primary);
    box-shadow: var(--shadow-lg);
    transform: translateY(-4px);
}

.expertise-card h3 { color: var(--primary); margin-bottom: 1.5rem; }

.skill-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.8rem;
}

.skill-tag {
    background: white;
    border: 1px solid var(--border);
    color: var(--primary);
    padding: 0.5rem 1rem;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 600;
    transition: all 0.2s;
}

.skill-tag:hover {
    background: var(--primary);
    color: white;
    border-color: var(--primary);
}

/* Experience Timeline */
.timeline {
    position: relative;
    padding-left: 2rem;
}

.timeline::before {
    content: '';
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 2px;
    background: linear-gradient(180deg, var(--primary), var(--accent));
}

.timeline-item {
    margin-bottom: 2.5rem;
    position: relative;
}

.timeline-item::before {
    content: '';
    position: absolute;
    left: -14px;
    top: 8px;
    width: 10px;
    height: 10px;
    background: var(--primary);
    border: 3px solid white;
    border-radius: 50%;
    box-shadow: 0 0 0 3px var(--primary-light);
}

.timeline-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 0.5rem;
    flex-wrap: wrap;
    gap: 1rem;
}

.timeline-title { font-size: 1.1rem; font-weight: 700; }

.timeline-company { color: var(--primary); font-weight: 600; }

.timeline-period { color: var(--text-secondary); font-size: 0.95rem; }

.timeline-highlights {
    margin-top: 1rem;
    padding-left: 1rem;
}

.timeline-highlights li {
    color: var(--text-secondary);
    margin-bottom: 0.8rem;
    line-height: 1.7;
}

/* Education Grid */
.education-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
}

.education-card {
    background: linear-gradient(135deg, var(--primary-light), rgba(0, 212, 170, 0.05));
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 2.5rem;
}

.education-card h3 { color: var(--primary); margin-bottom: 0.5rem; }

.education-field { color: var(--text-secondary); font-weight: 600; margin-bottom: 1rem; }

.education-meta { display: flex; justify-content: space-between; color: var(--text-secondary); font-size: 0.9rem; }

/* Awards & Publications */
.awards-list, .publications-list {
    list-style: none;
}

.awards-list li, .publications-list li {
    padding: 1.2rem;
    margin-bottom: 1rem;
    background: var(--gray-50);
    border-left: 3px solid var(--primary);
    border-radius: 4px;
    color: var(--text-secondary);
}

.awards-list li strong { color: var(--text-primary); }

/* Footer */
footer {
    background: var(--gray-900);
    color: var(--gray-300);
    padding: 3rem 24px;
    text-align: center;
}

footer a { color: var(--accent); text-decoration: none; }

footer a:hover { text-decoration: underline; }

/* Responsive */
@media (max-width: 1024px) {
    .hero-content { grid-template-columns: 1fr; }
    .avatar-ring { width: 300px; height: 300px; font-size: 120px; }
    h1 { font-size: 2.5rem; }
    h2 { font-size: 1.8rem; }
}

@media (max-width: 768px) {
    h1 { font-size: 2rem; }
    h2 { font-size: 1.5rem; }
    nav { padding: 0 16px; }
    .nav-menu { gap: 1.5rem; font-size: 0.9rem; }
    .hero { padding: 3rem 16px; }
    .expertise-grid, .education-grid { grid-template-columns: 1fr; }
    .cta-buttons { flex-direction: column; }
    section { padding: 3rem 16px; }
    .timeline { padding-left: 1rem; }
}
</style>
"""

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="{{ lang }}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }} - Luqi Dong</title>
    <meta name="description" content="{{ description }}">
    {{ styles|safe }}
</head>
<body>
<div class="wrapper">
    <nav>
        <div class="container">
            <div class="nav-inner">
                <a href="/" class="logo">👨‍🎓 Luqi</a>
                <ul class="nav-menu">
                    <li><a href="#expertise">{{ expertise_label }}</a></li>
                    <li><a href="#experience">{{ experience_label }}</a></li>
                    <li><a href="#education">{{ education_label }}</a></li>
                </ul>
                <button class="lang-toggle" onclick="toggleLanguage()">{{ lang_toggle }}</button>
            </div>
        </div>
    </nav>

    <main>
        <!-- Hero Section -->
        <section class="hero">
            <div class="container">
                <div class="hero-content">
                    <div class="hero-text">
                        <h1>{{ name }}</h1>
                        <p class="hero-subtitle">{{ title }}</p>
                        <p>{{ bio }}</p>
                        <div class="badges-group">
                            <span class="badge">🤖 LLM Engineering</span>
                            <span class="badge">📊 Data Science</span>
                            <span class="badge">🗺️ Spatial AI</span>
                        </div>
                        <div class="cta-buttons">
                            <a href="mailto:{{ email }}" class="btn btn-primary">{{ contact_label }}</a>
                            <a href="{{ linkedin }}" target="_blank" class="btn btn-secondary">LinkedIn</a>
                        </div>
                    </div>
                    <div class="hero-visual">
                        <div class="avatar-ring">🚀</div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Expertise Section -->
        <section id="expertise">
            <div class="container">
                <h2>{{ expertise_label }}</h2>
                <div class="expertise-grid">
                    {{ expertise_html|safe }}
                </div>
            </div>
        </section>

        <!-- Experience Section -->
        <section id="experience">
            <div class="container">
                <h2>{{ experience_label }}</h2>
                <div class="timeline">
                    {{ experience_html|safe }}
                </div>
            </div>
        </section>

        <!-- Education Section -->
        <section id="education">
            <div class="container">
                <h2>{{ education_label }}</h2>
                <div class="education-grid">
                    {{ education_html|safe }}
                </div>
                <h3 style="margin-top: 3rem;">{{ awards_label }}</h3>
                <ul class="awards-list">
                    {{ awards_html|safe }}
                </ul>
                <h3 style="margin-top: 3rem;">{{ publications_label }}</h3>
                <ul class="publications-list">
                    {{ publications_html|safe }}
                </ul>
            </div>
        </section>
    </main>

    <footer>
        <div class="container">
            <p>Made with ❤️ by Luqi Dong | © 2026 | 
                <a href="https://github.com/rockyistt/personal-website" target="_blank">GitHub</a>
            </p>
        </div>
    </footer>
</div>

<script>
function toggleLanguage() {
    const currentLang = document.documentElement.lang;
    const newLang = currentLang === 'en' ? 'zh' : 'en';
    window.location.href = '/?lang=' + newLang;
}
</script>
</body>
</html>
"""

def get_language():
    """Get current language from request"""
    return request.args.get('lang', 'en')

def render_content(lang):
    """Render page content based on language"""
    is_en = lang == 'en'
    
    # Labels
    labels = {
        'expertise': 'Core Competencies' if is_en else '核心能力',
        'experience': 'Professional Experience' if is_en else '工作经验',
        'education': 'Education & Awards' if is_en else '教育与获奖',
        'awards': 'Awards' if is_en else '获奖',
        'publications': 'Publications' if is_en else '发表论文',
        'contact': 'Get in Touch' if is_en else '联系我',
        'lang_toggle': '中文' if is_en else 'English',
        'title': PROFILE['title_en'] if is_en else PROFILE['title_zh'],
        'description': 'Professional portfolio of Luqi Dong, LLM Engineer and Researcher' if is_en else '董鲁祺的专业作品集，大模型工程师和研究员',
    }
    
    # Expertise HTML
    expertise_data = EXPERTISE['en'] if is_en else EXPERTISE['zh']
    expertise_html = ''.join([
        f"""<div class="expertise-card">
            <h3>{item['category']}</h3>
            <div class="skill-tags">
                {''.join([f'<span class="skill-tag">{skill}</span>' for skill in item['skills']])}
            </div>
        </div>""" for item in expertise_data
    ])
    
    # Experience HTML
    experience_data = EXPERIENCES['en'] if is_en else EXPERIENCES['zh']
    experience_html = ''.join([
        f"""<div class="timeline-item">
            <div class="timeline-header">
                <div>
                    <div class="timeline-title">{exp['title']}</div>
                    <div class="timeline-company">{exp['company']}</div>
                </div>
                <div class="timeline-period">{exp['period']}</div>
            </div>
            <ul class="timeline-highlights">
                {''.join([f'<li>{h}</li>' for h in exp['highlights']])}
            </ul>
        </div>""" for exp in experience_data
    ])
    
    # Education HTML
    education_data = EDUCATION['en'] if is_en else EDUCATION['zh']
    education_html = ''.join([
        f"""<div class="education-card">
            <h3>{edu['school']}</h3>
            <div class="education-field">{edu['degree']} in {edu['field']}</div>
            <div class="education-meta">
                <span>{edu['year']}</span>
                <span>{edu['location']}</span>
            </div>
        </div>""" for edu in education_data
    ])
    
    # Awards HTML
    awards_data = AWARDS['en'] if is_en else AWARDS['zh']
    awards_html = ''.join([f'<li><strong>✨</strong> {award}</li>' for award in awards_data])
    
    # Publications HTML
    publications_data = PUBLICATIONS['en'] if is_en else PUBLICATIONS['zh']
    publications_html = ''.join([
        f"""<li>
            <strong>{pub['title']}</strong><br>
            <em>{pub['journal']}</em> ({pub['year']}) | DOI: {pub['doi']}
        </li>""" for pub in publications_data
    ])
    
    return {
        'lang': lang,
        'name': PROFILE['name'],
        'title': labels['title'],
        'description': labels['description'],
        'bio': PROFILE_BIO['en'] if is_en else PROFILE_BIO['zh'],
        'email': PROFILE['email'],
        'linkedin': PROFILE['linkedin'],
        'expertise_label': labels['expertise'],
        'experience_label': labels['experience'],
        'education_label': labels['education'],
        'awards_label': labels['awards'],
        'publications_label': labels['publications'],
        'contact_label': labels['contact'],
        'lang_toggle': labels['lang_toggle'],
        'expertise_html': expertise_html,
        'experience_html': experience_html,
        'education_html': education_html,
        'awards_html': awards_html,
        'publications_html': publications_html,
        'styles': STYLES,
    }

@app.route("/")
def home():
    lang = get_language()
    context = render_content(lang)
    return render_template_string(HTML_TEMPLATE, **context)

@app.route("/health")
def health():
    return {"status": "ok"}, 200
