# GitHub Actions & CI/CD Lab

معمل عملي وهندسي موحد لدراسة وتطبيق أتمتة التكامل والنشر المستمر (**`CI/CD`**) باستخدام **`GitHub Actions`** لرفع جودة المشاريع الهندسية وأنظمة الذكاء الاصطناعي (`Linting`, `Pytest`, `Docker Build & Push`, `Automated Deployment`).

* لوحة المزامنة المركزية: [SYNC.md](file:///D:/Code/ai-ml/SYNC.md)
* دليل تشغيل الوكيل: [AGENTS.md](./AGENTS.md)

---

## هيكل المعمل (`Lab Architecture`)

```text
github-actions-lab/
├── README.md          # خارطة الدراسة المرتبة
├── AGENTS.md          # قواعد التشغيل والتوثيق والتطبيق للوكيل
├── .gitignore         # قواعد تجاهل الأسرار وملفات التدريب المحلية (practice/)
├── docs/              # الشرح المعماري بالعربية لكل درس
├── workflows/         # أمثلة ملفات YAML النظيفة والعملية
└── practice/          # مساحة التدريب اليدوي المحلية (غير مرفوعة على GitHub)
```

---

## خارطة الدراسة

| # | الموضوع | التوثيق (`docs/`) | التطبيق (`workflows/`) | الحالة |
| :---: | :--- | :--- | :--- | :---: |
| **01** | لماذا يتجاوز `GitHub Actions` مجرد `CI/CD`؟ | [01-beyond-cicd](./docs/01-beyond-cicd/README.md) | [01-beyond-cicd](./workflows/01-beyond-cicd/) | مكتمل |
| **02** | نظرة شاملة على بنية `GitHub Actions` | [02-github-actions-from-1000-feet](./docs/02-github-actions-from-1000-feet/README.md) | [02-github-actions-from-1000-feet](./workflows/02-github-actions-from-1000-feet/) | مكتمل |
| **03** | نموذج التسعير في `GitHub` و`Actions` | [03-github-pricing-model](./docs/03-github-pricing-model/README.md) | [03-github-pricing-model](./workflows/03-github-pricing-model/) | مكتمل |
| **04** | بناء أول `GitHub Actions Workflow` | [04-first-workflow](./docs/04-first-workflow/README.md) | [04-first-workflow](./workflows/04-first-workflow/) | مكتمل |
| **05** | أساسيات `YAML` لـ `GitHub Actions` | [05-yaml-basics](./docs/05-yaml-basics/README.md) | [05-yaml-basics](./workflows/05-yaml-basics/) | مكتمل |
| **06** | المحفزات المعتمدة على الأحداث (`Webhook Triggers`) | [06-webhook-triggers](./docs/06-webhook-triggers/README.md) | [06-webhook-triggers](./workflows/06-webhook-triggers/) | مكتمل |
| **07** | المحفزات المجدولة (`Scheduled Triggers` و`Cron`) | [07-scheduled-triggers](./docs/07-scheduled-triggers/README.md) | [07-scheduled-triggers](./workflows/07-scheduled-triggers/) | مكتمل |
| **08** | المحفزات اليدوية (`Manual Triggers`) | [08-manual-triggers](./docs/08-manual-triggers/README.md) | [08-manual-triggers](./workflows/08-manual-triggers/) | مكتمل |
| **09** | *(بانتظار الـ Transcript التالي)* | قادم | قادم | قيد الانتظار |
