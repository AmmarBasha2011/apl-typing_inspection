Last updated: 2026-12-07

# مكتبة typing_inspection للغة APL

مكتبة typing_inspection للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `typing_inspection`.

## التثبيت

```
عمار مكتبة تحميل typing_inspection
```

أو من داخل مشروعك:

```apl
استورد typing_inspection
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `typing_inspection`، فلازم تكون متسطبة:

```
pip install typing-inspection
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 8، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيبينج_ينسبيكتيون_تيبينج_وبجيكتس_هل_ديبريكاتيد` | `typing_inspection.typing_objects.is_deprecated` | دالة |
| `تيبينج_ينسبيكتيون_تيبينج_وبجيكتس_هل_ناميدتوبل` | `typing_inspection.typing_objects.is_namedtuple` | دالة |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك` | `typing_inspection.introspection.AnnotationSource` | دالة |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_جلب_ليتيرال_قيم` | `typing_inspection.introspection.get_literal_values` | دالة |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_فوربيدين_كواليفير` | `typing_inspection.introspection.ForbiddenQualifier` | دالة |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_هل_اتحاد_وريجين` | `typing_inspection.introspection.is_union_origin` | دالة |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_ينسبيكت_انوتاتيون` | `typing_inspection.introspection.inspect_annotation` | دالة |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_ينسبيكتيد_انوتاتيون` | `typing_inspection.introspection.InspectedAnnotation` | دالة |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_ANY` | `typing_inspection.introspection.AnnotationSource.ANY` | ثابت |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_BARE` | `typing_inspection.introspection.AnnotationSource.BARE` | ثابت |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_CLASS` | `typing_inspection.introspection.AnnotationSource.CLASS` | ثابت |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_NAMED_TUPLE` | `typing_inspection.introspection.AnnotationSource.NAMED_TUPLE` | ثابت |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_TYPED_DICT` | `typing_inspection.introspection.AnnotationSource.TYPED_DICT` | ثابت |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_اسيجنمينت_OR_فاريابل` | `typing_inspection.introspection.AnnotationSource.ASSIGNMENT_OR_VARIABLE` | ثابت |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_داتاكلاس` | `typing_inspection.introspection.AnnotationSource.DATACLASS` | ثابت |
| `تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_فونكتيون` | `typing_inspection.introspection.AnnotationSource.FUNCTION` | ثابت |
