# نظرة شاملة على بنية GitHub Actions

## الهيكل الهرمي للـ Workflow

في `GitHub Actions`، يُدار كل مسار أتمتة من خلال ملف `YAML` يُوضع حصراً داخل المجلد `.github/workflows/` في جذر المستودع. يمكن للمستودع الواحد أن يحتوي على عدة ملفات `Workflow` مستقلة (واحد للـ `CI/CD`، وآخر لإدارة الـ `Issues`، وثالث للأحداث المجتمعية مثل الـ `Stars`).

```mermaid
flowchart TD
    T[Trigger: on push / issues / watch] --> W[Workflow File in .github/workflows/*.yml]
    W --> J1[Job 1 - Parallel by default]
    W --> J2[Job 2 - Parallel or sequential via needs]
    J1 --> R1[Runner: GitHub-hosted or Self-hosted]
    R1 --> S1[Step 1: Sequential - uses actions/checkout]
    S1 --> S2[Step 2: Sequential - run shell or uses action]
```

---

## المكونات الأساسية

### 1. المحفزات (`Triggers - on`)
تحدد متى يبدأ الـ `Workflow` بالعمل:
- محفزات الكود: مثل `push` (ويمكن تقييده بفرع محدد لتجنب استهلاك دقائق التشغيل بلا داعٍ).
- محفزات المنصة: مثل فتح `issues` أو حدث `watch` (عند إضافة أو إزالة `Star` على المستودع).

### 2. المهام (`Jobs`) وبيئة التشغيل (`Runners`)
- ينقسم الـ `Workflow` إلى مهمة واحدة أو أكثر (`jobs`).
- **التنفيذ المتوازي افتراضياً**: تعمل جميع الـ `Jobs` بالتوازي (`In Parallel`) في نفس الوقت ما لم نحدد اعتمادية صريحة باستخدام الكلمة المفتاحية `needs` لفرض الترتيب.
- **الـ `Runner` (`runs-on`)**: هو البيئة أو الخادم الذي ينفذ الـ `Job`:
  - **GitHub-hosted Runners**: خوادم توفرها `GitHub` جاهزة (`ubuntu-latest` للينكس، و`windows-latest`، و`macos-latest`، أو حاويات `Docker`).
  - **Self-hosted Runners**: خادم خاص بك (في `Data Center` أو على `Cloud`) متصل بالإنترنت ومنصة `GitHub` لتشغيل المهام بمواصفاتك الخاصة.

### 3. الخطوات (`Steps`)
- تتكون كل `Job` من مجموعة خطوات (`steps`).
- **التنفيذ التسلسلي**: على عكس الـ `Jobs`، تعمل الـ `Steps` داخل المهمة الواحدة **بالتتابع (`Sequential`)** خطوة تلو الأخرى.
- نوعا الخطوات داخل `steps`:
  - **`uses`**: استدعاء `Action` جاهز من `Marketplace` (مثل `actions/checkout@v3`) أو `Action` مخصص مكتوب بـ `JavaScript` أو `TypeScript` لإعادة استخدام منطق معقد عبر عدة `Jobs` أو `Workflows`.
  - **`run`**: تنفيذ أوامر `Shell` مباشرة أو استدعاء أدوات مثبتة على الـ `Runner` (مثل `Python` أو `Node.js` أو `PHP`). وعند الحاجة لكتابة أكثر من سطر نستخدم علامة `|` (`Multi-line string` في `YAML`).

---

## قاعدة مهمة: الكود لا يُسحب تلقائياً (`Explicit Checkout`)

على عكس أدوات `CI/CD` التقليدية (مثل `Jenkins` و`GitLab CI` و`Bitbucket`) التي تسحب الكود تلقائياً عند بدء البايبلاين، فإن `GitHub Actions` **لا يضع كود المستودع داخل الـ `Runner` افتراضياً**.

**السبب المعماري:** لأن `GitHub Actions` مصمم لأتمتة مهام كثيرة لا تحتاج أصلاً لقراءة الكود (مثل إرسال تنبيه عند فتح `Issue` أو تلقي `Star`). لذلك، إذا احتاجت الـ `Job` إلى ملفات المستودع، يجب إضافة خطوة صريحة لسحب الكود عبر `actions/checkout`.

---

## أسئلة المقابلات التقنية (`Interview Q&A`)

1. **أين يجب وضع ملفات الـ `Workflow` لكي يتعرف عليها `GitHub`؟**
   - داخل المسار `.github/workflows/` بامتداد `.yml` أو `.yaml`.
2. **ما الفرق بين تنفيذ الـ `Jobs` وتنفيذ الـ `Steps`؟**
   - الـ `Jobs` تعمل بالتوازي (`Parallel`) افتراضياً ما لم تُربط بكلمة `needs`، بينما الـ `Steps` داخل الـ `Job` الواحدة تعمل بالتتابع (`Sequential`).
3. **لماذا يفشل أمر اختبار الكود إذا نسينا `actions/checkout`؟**
   - لأن الـ `Runner` يبدأ بمساحة عمل فارغة؛ فعلى عكس `Jenkins` أو `GitLab CI`، لا يقوم `GitHub Actions` بسحب الكود تلقائياً ما لم تستدعِ `actions/checkout` صراحةً.
4. **متى نلجأ إلى `Self-hosted Runner` بدلاً من `GitHub-hosted Runner`؟**
   - عند الحاجة لمواصفات عتاد مخصصة (مثل `GPU` أو ذاكرة كبيرة)، أو الوصول لموارد داخلية في شبكة خاصة، أو التحكم الكامل في بيئة التشغيل.
