Last updated: 2026-12-04

# مكتبة async_property للغة APL

مكتبة async_property للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `async_property`.

## التثبيت

```
عمار مكتبة تحميل async_property
```

أو من داخل مشروعك:

```apl
استورد async_property
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `async_property`، فلازم تكون متسطبة:

```
pip install async-property
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 23، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسينك_بروبيرتي_أساس_اسينك_بروبيرتي` | `async_property.base.async_property` | دالة |
| `اسينك_بروبيرتي_أساس_اسينك_بروبيرتي_ديسكريبتور` | `async_property.base.AsyncPropertyDescriptor` | دالة |
| `اسينك_بروبيرتي_أساس_اسينك_بروبيرتي_ديسكريبتور_اويتابل_فقط` | `async_property.base.AsyncPropertyDescriptor.awaitable_only` | دالة |
| `اسينك_بروبيرتي_أساس_اسينك_بروبيرتي_ديسكريبتور_جلب_لودير` | `async_property.base.AsyncPropertyDescriptor.get_loader` | دالة |
| `اسينك_بروبيرتي_بروكسي_اويتابل_فقط` | `async_property.proxy.AwaitableOnly` | دالة |
| `اسينك_بروبيرتي_لودير_اويت_لودير` | `async_property.loader.AwaitLoader` | دالة |
| `اسينك_بروبيرتي_لودير_اويت_لودير_ميتا` | `async_property.loader.AwaitLoaderMeta` | دالة |
| `اسينك_بروبيرتي_لودير_جلب_لوديرس` | `async_property.loader.get_loaders` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي` | `async_property.cached.async_cached_property` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور` | `async_property.cached.AsyncCachedPropertyDescriptor` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_الريدي_لوديد` | `async_property.cached.AsyncCachedPropertyDescriptor.already_loaded` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_ذاكرة_مؤقتة` | `async_property.cached.AsyncCachedPropertyDescriptor.get_cache` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_ذاكرة_مؤقتة_قيمة` | `async_property.cached.AsyncCachedPropertyDescriptor.get_cache_value` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_قفل` | `async_property.cached.AsyncCachedPropertyDescriptor.get_lock` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_لودير` | `async_property.cached.AsyncCachedPropertyDescriptor.get_loader` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_ينستانك_حالة` | `async_property.cached.AsyncCachedPropertyDescriptor.get_instance_state` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_ديل_ذاكرة_مؤقتة_قيمة` | `async_property.cached.AsyncCachedPropertyDescriptor.del_cache_value` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_ديليتير` | `async_property.cached.AsyncCachedPropertyDescriptor.deleter` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_سيتير` | `async_property.cached.AsyncCachedPropertyDescriptor.setter` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_ضبط_ذاكرة_مؤقتة_قيمة` | `async_property.cached.AsyncCachedPropertyDescriptor.set_cache_value` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_نوت_لوديد` | `async_property.cached.AsyncCachedPropertyDescriptor.not_loaded` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_يملك_ذاكرة_مؤقتة_قيمة` | `async_property.cached.AsyncCachedPropertyDescriptor.has_cache_value` | دالة |
| `اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ينستانك_حالة` | `async_property.cached.AsyncCachedPropertyInstanceState` | دالة |
| `اسينك_بروبيرتي_أساس_ينفاليد_اكتيون` | `async_property.base.INVALID_ACTION` | ثابت |
| `اسينك_بروبيرتي_لودير_AWAIT_لودير_ATTR` | `async_property.loader.AWAIT_LOADER_ATTR` | ثابت |
| `اسينك_بروبيرتي_مخزّن_ASYNC_بروبيرتي_ATTR` | `async_property.cached.ASYNC_PROPERTY_ATTR` | ثابت |
