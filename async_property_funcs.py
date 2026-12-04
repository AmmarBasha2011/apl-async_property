"""مولّد تلقائياً — مكتبة async_property لـ APL.

مكتبة async_property للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية async_property، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNC_PROPERTY_FUNCS = {
    "اسينك_بروبيرتي_أساس_اسينك_بروبيرتي": "async_property.base.async_property",
    "اسينك_بروبيرتي_أساس_اسينك_بروبيرتي_ديسكريبتور": "async_property.base.AsyncPropertyDescriptor",
    "اسينك_بروبيرتي_أساس_اسينك_بروبيرتي_ديسكريبتور_اويتابل_فقط": "async_property.base.AsyncPropertyDescriptor.awaitable_only",
    "اسينك_بروبيرتي_أساس_اسينك_بروبيرتي_ديسكريبتور_جلب_لودير": "async_property.base.AsyncPropertyDescriptor.get_loader",
    "اسينك_بروبيرتي_بروكسي_اويتابل_فقط": "async_property.proxy.AwaitableOnly",
    "اسينك_بروبيرتي_لودير_اويت_لودير": "async_property.loader.AwaitLoader",
    "اسينك_بروبيرتي_لودير_اويت_لودير_ميتا": "async_property.loader.AwaitLoaderMeta",
    "اسينك_بروبيرتي_لودير_جلب_لوديرس": "async_property.loader.get_loaders",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي": "async_property.cached.async_cached_property",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور": "async_property.cached.AsyncCachedPropertyDescriptor",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_الريدي_لوديد": "async_property.cached.AsyncCachedPropertyDescriptor.already_loaded",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_ذاكرة_مؤقتة": "async_property.cached.AsyncCachedPropertyDescriptor.get_cache",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_ذاكرة_مؤقتة_قيمة": "async_property.cached.AsyncCachedPropertyDescriptor.get_cache_value",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_قفل": "async_property.cached.AsyncCachedPropertyDescriptor.get_lock",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_لودير": "async_property.cached.AsyncCachedPropertyDescriptor.get_loader",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_جلب_ينستانك_حالة": "async_property.cached.AsyncCachedPropertyDescriptor.get_instance_state",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_ديل_ذاكرة_مؤقتة_قيمة": "async_property.cached.AsyncCachedPropertyDescriptor.del_cache_value",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_ديليتير": "async_property.cached.AsyncCachedPropertyDescriptor.deleter",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_سيتير": "async_property.cached.AsyncCachedPropertyDescriptor.setter",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_ضبط_ذاكرة_مؤقتة_قيمة": "async_property.cached.AsyncCachedPropertyDescriptor.set_cache_value",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_نوت_لوديد": "async_property.cached.AsyncCachedPropertyDescriptor.not_loaded",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ديسكريبتور_يملك_ذاكرة_مؤقتة_قيمة": "async_property.cached.AsyncCachedPropertyDescriptor.has_cache_value",
    "اسينك_بروبيرتي_مخزّن_اسينك_مخزّن_بروبيرتي_ينستانك_حالة": "async_property.cached.AsyncCachedPropertyInstanceState",
}

ASYNC_PROPERTY_CONSTS = {
    "اسينك_بروبيرتي_أساس_ينفاليد_اكتيون": "async_property.base.INVALID_ACTION",
    "اسينك_بروبيرتي_لودير_AWAIT_لودير_ATTR": "async_property.loader.AWAIT_LOADER_ATTR",
    "اسينك_بروبيرتي_مخزّن_ASYNC_بروبيرتي_ATTR": "async_property.cached.ASYNC_PROPERTY_ATTR",
}

IMPORT_MODULES = ['async_property', 'async_property.base', 'async_property.cached', 'async_property.loader', 'async_property.proxy']
IMPORT_CHECK = r"(?<![\w.])(?:async_property)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNC_PROPERTY_HELP = [
    "# async_property - مكتبة async_property للغة APL",
]

_ASYNC_PROPERTY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _async_property_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNC_PROPERTY_CONSTS:
        return ASYNC_PROPERTY_CONSTS[word]
    if word in ASYNC_PROPERTY_FUNCS:
        return ASYNC_PROPERTY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNC_PROPERTY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNC_PROPERTY_TOKEN.sub(_async_property_replace, text)
