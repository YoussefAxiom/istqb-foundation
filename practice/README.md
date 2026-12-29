# ISTQB Foundation syllabus — test design techniques as code

## English

**Course:** MaharaTech: ISTQB Foundation Level (completed 29 December 2026).

**Not a certification:** this is a MaharaTech preparation course that follows the ISTQB Foundation syllabus. It is not the ISTQB CTFL exam, no ISTQB certificate was issued for it, and nothing here claims one. The certificate this course did produce is the MaharaTech completion record.

**What was built:** The syllabus techniques as generators: equivalence partitioning, the 3-value boundary set, decision tables over any number of conditions, and a branch-coverage calculator that says whether a suite is complete.

**How to run it:**
```bash
python3 -m unittest -v
```

**What was tested:** 6 unit tests: partitions, boundaries, decision-table size and uniqueness, coverage maths, duplicate handling. All passing.

## العربية

**الكورس:** MaharaTech: ISTQB Foundation Level (خلص ٢٩ ديسمبر ٢٠٢٦).

**مش شهادة ISTQB:** ده كورس تحضيري على منهج ISTQB Foundation، **مش** امتحان ISTQB CTFL، ومفيش شهادة ISTQB صادرة عنه، ومفيش حاجة هنا بتدّعي كده. الشهادة اللي الكورس ده أنتجها هي شهادة إتمام MaharaTech.

**اللي اتبني:** تقنيات تصميم الاختبارات من المنهج كمولّدات: تقسيم فئات التكافؤ، قيم الحدود الثلاثية، جداول القرار لأي عدد شروط، وحساب تغطية الفروع.

**طريقة التشغيل:**
```bash
شغّل python3 -m unittest -v
```

**اللي اتجرب:** ٦ اختبارات: الفئات، الحدود، حجم جدول القرار وتميّزه، حساب التغطية، التكرارات. كلها ناجحة.
