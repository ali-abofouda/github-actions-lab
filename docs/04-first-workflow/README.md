# بناء أول GitHub Actions Workflow عملياً

## إنشاء الـ Workflow من البداية

عند فتح تبويب `Actions` في أي مستودع جديد على `GitHub`، تظهر قوالب جاهزة (`Templates`) مثل النشر على `Azure` أو `Amazon ECS` أو `GKE`. للبدء من الصفر نختار `set up a workflow yourself`، فيُنشئ `GitHub` ملفاً داخل المسار الإلزامي `.github/workflows/main.yml`.

### التحقق الفوري في المحرر (`Editor Validation`)
عند كتابة `name` فقط دون تحديد المحفز (`on`) والمهام (`jobs`)، يظهر خط أحمر متعرج في المحرر. هذا يعني أن بنية الـ `Workflow` ما زالت غير مكتملة، وبالوقوف بالمؤشر على الخط الأحمر يوضح المحرر المفاتيح الجذرية المطلوبة (`Root Keys`).

---

## دورة حياة تنفيذ الـ `Job` في السجلات (`Logs`)

عند عمل `Commit` للملف عبر محرر `GitHub` المباشر (مما يولّد `push` تلقائياً على فرع `main`)، يبدأ الـ `Workflow` بالعمل. عند فتح السجلات داخل تبويب `Actions`، يضيف `GitHub` خطوتين تلقائيتين حول خطواتك:

```mermaid
flowchart LR
    A[Commit & Push to main] --> B[Trigger: on push]
    B --> C[Set up job - تلقائي]
    C --> D[Step 1: Print welcome message]
    D --> E[Step 2: Checkout repository via actions/checkout]
    E --> F[Step 3: List repository files via ls -la]
    F --> G[Complete job - تلقائي]
```

- **`Set up job`**: تهيئة بيئة الـ `Runner` (`ubuntu-latest`) وتحميل الـ `Actions` المستخدمة.
- **خطواتك المعرّفة بـ `name`**: تسمية كل خطوة ضرورية لتتبع المخرجات (`Stdout`) واكتشاف مكان أي خطأ بسرعة في السجلات.
- **`Complete job`**: تنظيف البيئة وإنهاء المهمة.

---

## التحقق من سحب الكود (`actions/checkout` + `ls -la`)

### 1. اختيار الـ `Action` من `Marketplace`
في `GitHub Marketplace` توجد إجراءات رسمية (مثل `actions/checkout` من فريق `GitHub`) وأخرى من المجتمع. يُنصح بمراجعة عدد الـ `Stars` وتوثيق الإجراء قبل استخدامه، واستخدام آخر إصدار مستقر (مثل `actions/checkout@v4.2.2`) ما لم يكن هناك متطلب توافق لإصدار محدد.

كما يمكن تمرير معاملات اختيارية عبر الكلمة المفتاحية `with` (مثل تحديد `repository` أو `ref` لسحب فرع أو `Commit` أو `Tag` معين) تماماً مثل تمرير `Arguments` لدالة برمجية.

### 2. إثبات سحب المستودع
إضافة خطوة `run: ls -la` بعد `actions/checkout` تعرض الملفات والمجلدات المخفية في مساحة عمل الـ `Runner`:
- `.git`: مجلد `Git` الخاص بالمستودع.
- `.github`: المجلد الذي يحتوي على `workflows/`.

ظهور هذين المجلدين يثبت عملياً أن `actions/checkout` قام بسحب المستودع بنجاح إلى بيئة الـ `Runner`.

---

## أسئلة المقابلات التقنية (`Interview Q&A`)

1. **ما هي المفاتيح الجذرية الإلزامية (`Required Root Keys`) في أي ملف `GitHub Actions Workflow`؟**
   - المفتاح `on` (لتحديد المحفز) والمفتاح `jobs` (لتحديد مهمة واحدة على الأقل)، بينما `name` اختياري لكنه مهم لقراءة السجلات.
2. **ما فائدة إعطاء `name` لكل `Step` داخل الـ `Job`؟**
   - يظهر الاسم بوضوح في واجهة السجلات (`Logs`) داخل تبويب `Actions`، مما يسهل تتبع مخرجات كل خطوة وتشخيص الأخطاء بسرعة.
3. **ما دور الكلمة المفتاحية `with` عند استخدام `uses`؟**
   - تُستخدم لتمرير مدخلات (`Inputs / Parameters`) اختيارية أو مطلوبة للـ `Action`، مثل تحديد `ref` أو `repository` في `actions/checkout`.
