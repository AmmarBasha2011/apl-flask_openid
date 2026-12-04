"""مولّد تلقائياً — مكتبة flask_openid لـ APL.

مكتبة flask_openid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_openid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_OPENID_FUNCS = {
    "فلاسك_وبينيد_افتح_ID": "flask_openid.OpenID",
    "فلاسك_وبينيد_افتح_ID_اتاتش_ريج_معلومات": "flask_openid.OpenID.attach_reg_info",
    "فلاسك_وبينيد_افتح_ID_بعد_لوجين": "flask_openid.OpenID.after_login",
    "فلاسك_وبينيد_افتح_ID_تري_لوجين": "flask_openid.OpenID.try_login",
    "فلاسك_وبينيد_افتح_ID_تشيك_ساف_روت": "flask_openid.OpenID.check_safe_root",
    "فلاسك_وبينيد_افتح_ID_جلب_التالي_ورل": "flask_openid.OpenID.get_next_url",
    "فلاسك_وبينيد_افتح_ID_جلب_سوكسيس_ورل": "flask_openid.OpenID.get_success_url",
    "فلاسك_وبينيد_افتح_ID_جلب_كورينت_ورل": "flask_openid.OpenID.get_current_url",
    "فلاسك_وبينيد_افتح_ID_ريسبونس": "flask_openid.OpenIDResponse",
    "فلاسك_وبينيد_افتح_ID_سيجنال_خطأ": "flask_openid.OpenID.signal_error",
    "فلاسك_وبينيد_افتح_ID_فيتش_خطأ": "flask_openid.OpenID.fetch_error",
    "فلاسك_وبينيد_افتح_ID_لوجينهاندلير": "flask_openid.OpenID.loginhandler",
    "فلاسك_وبينيد_افتح_ID_يرورهاندلير": "flask_openid.OpenID.errorhandler",
    "فلاسك_وبينيد_افتح_ID_ينيت_اب": "flask_openid.OpenID.init_app",
    "فلاسك_وبينيد_ريج_لوكوب": "flask_openid.RegLookup",
    "فلاسك_وبينيد_ريج_لوكوب_جلب": "flask_openid.RegLookup.get",
    "فلاسك_وبينيد_ريج_لوكوب_جلب_كومبينيد": "flask_openid.RegLookup.get_combined",
    "فلاسك_وبينيد_ريج_لوكوب_جلب_وري": "flask_openid.RegLookup.get_uri",
    "فلاسك_وبينيد_سوفتينت": "flask_openid.softint",
    "فلاسك_وبينيد_سيسيون_غلاف": "flask_openid.SessionWrapper",
    "فلاسك_وبينيد_سيسيون_غلاف_جلب": "flask_openid.SessionWrapper.get",
    "فلاسك_وبينيد_يسترينج": "flask_openid.isstring",
}

FLASK_OPENID_CONSTS = {
    "فلاسك_وبينيد_SETUP_نيديد": "flask_openid.SETUP_NEEDED",
    "فلاسك_وبينيد_سوكسيس": "flask_openid.SUCCESS",
    "فلاسك_وبينيد_فيلور": "flask_openid.FAILURE",
    "فلاسك_وبينيد_كانسيل": "flask_openid.CANCEL",
}

IMPORT_MODULES = ['flask_openid']
IMPORT_CHECK = r"(?<![\w.])(?:flask_openid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_OPENID_HELP = [
    "# flask_openid - مكتبة flask_openid للغة APL",
]

_FLASK_OPENID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_openid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_OPENID_CONSTS:
        return FLASK_OPENID_CONSTS[word]
    if word in FLASK_OPENID_FUNCS:
        return FLASK_OPENID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_OPENID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_OPENID_TOKEN.sub(_flask_openid_replace, text)
