import webview

html_code = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            padding: 0;
            overflow: hidden;
            background-color: black;
            font-family: 'Segoe UI', Tahoma, sans-serif;
            color: #e0ffe0;
        }
        canvas {
            position: fixed;
            top: 0;
            left: 0;
            z-index: 1;
        }
        .container {
            position: relative;
            z-index: 2;
            width: 90%;
            max-width: 950px;
            height: 85vh;
            margin: 7vh auto;
            background: rgba(5, 15, 8, 0.88);
            border: 2px solid #00ff41;
            border-radius: 12px;
            box-shadow: 0 0 25px rgba(0, 255, 65, 0.4);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        .header {
            background: rgba(0, 40, 15, 0.95);
            padding: 15px 25px;
            border-bottom: 1px solid #00ff41;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .header h1 {
            margin: 0;
            font-size: 22px;
            color: #00ff41;
            text-shadow: 0 0 8px #00ff41;
        }
        .tabs {
            display: flex;
            gap: 10px;
        }
        .tab-btn {
            background: transparent;
            color: #00ff41;
            border: 1px solid #00ff41;
            padding: 8px 16px;
            border-radius: 6px;
            cursor: pointer;
            font-weight: bold;
            transition: 0.3s;
        }
        .tab-btn.active, .tab-btn:hover {
            background: #00ff41;
            color: #000;
        }
        .content {
            padding: 25px;
            overflow-y: auto;
            flex: 1;
            line-height: 1.8;
        }
        .section { display: none; }
        .section.active { display: block; }
        .card {
            background: rgba(0, 255, 65, 0.06);
            border-right: 4px solid #00ff41;
            padding: 15px;
            margin-bottom: 15px;
            border-radius: 6px;
        }
        .card h3 {
            margin: 0 0 8px 0;
            color: #00ff41;
        }
        .cmd-box {
            background: #000;
            color: #00ff41;
            padding: 10px 15px;
            border-radius: 5px;
            font-family: 'Courier New', monospace;
            direction: ltr;
            text-align: left;
            margin-top: 8px;
            border: 1px dashed #008f11;
        }
        ::-webkit-scrollbar { width: 8px; }
        ::-webkit-scrollbar-thumb { background: #00ff41; border-radius: 4px; }
    </style>
</head>
<body>
    <canvas id="matrix"></canvas>

    <div class="container">
        <div class="header">
            <h1>🛡️ أكاديمية الأمن السيبراني والهكر الأخلاقي</h1>
            <div class="tabs">
                <button class="tab-btn active" onclick="showTab('course', this)">🎓 دورة الهكر الأخلاقي</button>
                <button class="tab-btn" onclick="showTab('kali', this)">🐉 كتاب كالي لينكس</button>
            </div>
        </div>

        <div class="content">
            <!-- قسم الدورة التعليمية -->
            <div id="course" class="section active">
                <div class="card">
                    <h3>المرحلة 1: أساسيات الشبكات والأنظمة (Networking & OS)</h3>
                    <p>لا يمكنك حماية أو اختبار نظام لا تفهم كيف يعمل. ابدأ بفهم عناوين IP، البروتوكولات (TCP/IP, HTTP, DNS)، ونظام تشغيل Linux.</p>
                </div>
                <div class="card">
                    <h3>المرحلة 2: البرمجة للمختبرين الأمنيين (Python & Bash)</h3>
                    <p>تعلم بايثون لكتابة أدوات الفحص الخاصة بك وأتمتة المهام، وتعلم Bash للتحكم الكامل في سطر أوامر لينكس.</p>
                </div>
                <div class="card">
                    <h3>المرحلة 3: جمع المعلومات والفحص (Reconnaissance & Scanning)</h3>
                    <p>تعلم كيفية جمع البيانات المتاحة للعامة (OSINT) وفحص المنافذ والخدمات المفتوحة لاكتشاف نقاط الضعف المحتملة.</p>
                </div>
                <div class="card">
                    <h3>المرحلة 4: أمن تطبيقات الويب (Web Security - OWASP Top 10)</h3>
                    <p>دراسة الثغرات الشائعة مثل حقن قواعد البيانات (SQL Injection) والبرمجة العابرة للمواقع (XSS) وكيفية ترقيعها وحمايتها.</p>
                </div>
                <div class="card">
                    <h3>المرحلة 5: التدريب العملي القانوني (Labs & CTF)</h3>
                    <p>طبق ما تعلمته في بيئات قانونية مخصصة للتدريب مثل منصات <b>TryHackMe</b> و <b>Hack The Box</b>، واستهدف شهادات مثل <b>eJPT</b> و <b>CEH</b>.</p>
                </div>
            </div>

            <!-- قسم كتاب كالي لينكس -->
            <div id="kali" class="section">
                <div class="card">
                    <h3>الفصل الأول: ما هو نظام Kali Linux؟</h3>
                    <p>توزيعة لينكس مبنية على Debian، صُممت خصيصاً لاختبار الاختراق والتحقيق الجنائي الرقمي، وتحتوي على أكثر من 600 أداة أمنية مثبتة مسبقاً.</p>
                </div>
                <div class="card">
                    <h3>الفصل الثاني: أهم الأوامر الأساسية في الطرفية (Terminal)</h3>
                    <p>تحديث النظام والمستودعات:</p>
                    <div class="cmd-box">sudo apt update && sudo apt upgrade -y</div>
                    <p>التنقل وعرض الملفات والصلاحيات:</p>
                    <div class="cmd-box">ls -la | pwd | cd /var/www/html | chmod +x script.sh</div>
                </div>
                <div class="card">
                    <h3>الفصل الثالث: أشهر أدوات الفحص في كالي لينكس</h3>
                    <p><b>1. أداة Nmap:</b> لفحص الشبكات واكتشاف الأجهزة والمنافذ المفتوحة:</p>
                    <div class="cmd-box">nmap -sV -sC 192.168.1.1</div>
                    <p><b>2. أداة Gobuster:</b> لتخمين المسارات والملفات المخفية في المواقع:</p>
                    <div class="cmd-box">gobuster dir -u http://example.com -w /usr/share/wordlists/dirb/common.txt</div>
                    <p><b>3. أداة Metasploit:</b> إطار عمل متكامل لاختبار الثغرات وتقييم الأمان:</p>
                    <div class="cmd-box">msfconsole</div>
                </div>
            </div>
        </div>
    </div>

    <script>
        function showTab(tabId, btn) {
            document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            document.getElementById(tabId).classList.add('active');
            btn.classList.add('active');
        }

        const canvas = document.getElementById('matrix');
        const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;

        const letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%^&*()*&^%';
        const fontSize = 16;
        let columns = canvas.width / fontSize;
        let drops = Array(Math.floor(columns)).fill(1);

        function draw() {
            ctx.fillStyle = 'rgba(0, 0, 0, 0.05)';
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            ctx.fillStyle = '#0F0';
            ctx.font = fontSize + 'px monospace';

            for (let i = 0; i < drops.length; i++) {
                const text = letters.charAt(Math.floor(Math.random() * letters.length));
                ctx.fillText(text, i * fontSize, drops[i] * fontSize);
                if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
                    drops[i] = 0;
                }
                drops[i]++;
            }
        }
        setInterval(draw, 33);

        window.addEventListener('resize', () => {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
            columns = canvas.width / fontSize;
            drops = Array(Math.floor(columns)).fill(1);
        });
    </script>
</body>
</html>
"""

webview.create_window(
    title="أكاديمية الهكر الأخلاقي وكالي لينكس",
    html=html_code,
    width=1100,
    height=720
)
webview.start()
