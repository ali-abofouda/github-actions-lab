# المحفزات اليدوية (`Manual Triggers`: `workflow_dispatch` و`repository_dispatch`)

## لماذا نستخدم المحفزات اليدوية؟

تتيح المحفزات اليدوية تشغيل الـ `Workflow` بقرار بشري أو بأمر من نظام خارجي دون انتظار حدث `push` أو جدول زمني. وأبرز استخداماتها هو **النشر اليدوي إلى بيئة الإنتاج (`Manual Production Deployment`)** لحماية الإنتاج من التغييرات غير المعتمدة، أو استقبال تنبيهات الحوادث من أنظمة المراقبة الخارجية.

```mermaid
flowchart TD
    M[Manual Triggers] --> WD[workflow_dispatch]
    M --> RD[repository_dispatch]
    WD --> WD1[تشغيل عبر GitHub UI زر Run workflow]
    WD --> WD2[تشغيل عبر GitHub CLI: gh workflow run]
    WD --> WD3[يدعم inputs مثل choice و default و required]
    RD --> RD1[تشغيل حصراً عبر REST API POST /dispatches]
    RD --> RD2[يتطلب PAT بصلاحيات repo و workflow]
    RD --> RD3[يربط GitHub بأنظمة خارجية عبر event_type]
```

---

## 1. محفز `workflow_dispatch` (الواجهة و`GitHub CLI`)

يضيف هذا المحفز زر `Run workflow` داخل تبويب `Actions`، ويدعم تعريف مدخلات (`inputs`) يحددها المستخدم قبل التشغيل:
- **`description`**: نص توضيحي يظهر في الواجهة.
- **`required`**: إلزامية الإدخال (`true` / `false`).
- **`default`**: قيمة افتراضية آمنة (مثل `staging` بدلاً من `production` لتجنب النشر الخاطئ على الإنتاج).
- **`type: choice`** مع **`options:`**: قائمة منسدلة تحصر الاختيارات المسموح بها.
- قراءة القيمة داخل الخطوات عبر صيغة التعبيرات: `${{ inputs.environment }}`.

### التشغيل عبر `GitHub CLI` (`gh`)
1. تسجيل الدخول مرة واحدة: `gh auth login` (عبر المتصفح أو التوكن).
2. تشغيل الـ `Workflow` بالقيمة الافتراضية:
   ```bash
   gh workflow run manual.yml
   ```
3. تمرير مدخلات عبر الراية `-f`:
   ```bash
   gh workflow run manual.yml -f environment=production
   ```

---

## 2. محفز `repository_dispatch` (التشغيل عبر `API` خارجي)

على عكس `workflow_dispatch`، **لا يظهر** لهذا المحفز زر في الواجهة ولا يعمل عبر `gh workflow run`؛ بل يُستدعى **حصراً** عبر طلب `HTTP POST` من أنظمة خارجية (مثل `Prometheus` أو `PagerDuty` أو `Jenkins` أو سكريبتات بايثون).

- يحدد المفتاح `types:` أسماء الأحداث المقبولة (مثل `[incident_report]`).
- يتطلب الاستدعاء توكن وصول شخصي (`Personal Access Token - PAT`) بصلاحيات `repo` و`workflow`، مع مراعاة تحديد مدة صلاحية قصيرة وتدويره (`Rotation`) وحفظه في متغير بيئة (`$GITHUB_PAT`) دون كشفه في الكود أو السجلات:

```bash
curl -X POST \
  -H "Authorization: token $GITHUB_PAT" \
  -H "Accept: application/vnd.github.v3+json" \
  https://api.github.com/repos/<owner>/<repo>/dispatches \
  -d '{"event_type":"incident_report"}'
```

---

## أسئلة المقابلات التقنية (`Interview Q&A`)

1. **ما الفرق الجوهري بين `workflow_dispatch` و`repository_dispatch`؟**
   - `workflow_dispatch` يُشغّل من واجهة `GitHub` أو عبر `GitHub CLI` ويدعم `inputs` تفاعلية؛ بينما `repository_dispatch` يُحفز حصراً عبر `REST API` من أنظمة خارجية باستخدام `event_type` و`PAT`.
2. **لماذا نضبط `default: staging` عند تعريف مدخل `environment` في `workflow_dispatch`؟**
   - كإجراء وقائي (`Safe Default`) لحماية بيئة `production` من النشر غير المقصود إذا شغّل أحدهم الـ `Workflow` بسرعة دون تغيير الاختيار.
3. **ما هي الصلاحيات والممارسات الأمنية المطلوبة لتشغيل `repository_dispatch`؟**
   - يحتاج `PAT` بصلاحيات `repo` و`workflow`، ويجب حفظه في متغير بيئة أو مدير أسرار مع تحديد مدة انتهاء قصيرة وعمل `Rotation` دوري.
