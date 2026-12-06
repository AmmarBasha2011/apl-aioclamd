"""مولّد تلقائياً — مكتبة aioclamd لـ APL.

مكتبة aioclamd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aioclamd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOCLAMD_FUNCS = {
    "يوكلامد_بوفير_تو_لونج_خطأ": "aioclamd.BufferTooLongError",
    "يوكلامد_ريسبونس_خطأ": "aioclamd.ResponseError",
    "يوكلامد_كلامد_اسينك_كلينت": "aioclamd.ClamdAsyncClient",
    "يوكلامد_كلامد_اسينك_كلينت_بينج": "aioclamd.ClamdAsyncClient.ping",
    "يوكلامد_كلامد_اسينك_كلينت_ريلود": "aioclamd.ClamdAsyncClient.reload",
    "يوكلامد_كلامد_اسينك_كلينت_سكان": "aioclamd.ClamdAsyncClient.scan",
    "يوكلامد_كلامد_اسينك_كلينت_شوتدون": "aioclamd.ClamdAsyncClient.shutdown",
    "يوكلامد_كلامد_اسينك_كلينت_فيرسيون": "aioclamd.ClamdAsyncClient.version",
    "يوكلامد_كلامد_اسينك_كلينت_كونتسكان": "aioclamd.ClamdAsyncClient.contscan",
    "يوكلامد_كلامد_اسينك_كلينت_مولتيسكان": "aioclamd.ClamdAsyncClient.multiscan",
    "يوكلامد_كلامد_اسينك_كلينت_ينستريم": "aioclamd.ClamdAsyncClient.instream",
    "يوكلامد_كلامد_خطأ": "aioclamd.ClamdError",
    "يوكلامد_كلامد_كونيكتيون_خطأ": "aioclamd.ClamdConnectionError",
    "يوكلامد_كونيكتيون_مهلة_خطأ": "aioclamd.ConnectionTimeoutError",
}

AIOCLAMD_CONSTS = {
}

IMPORT_MODULES = ['aioclamd']
IMPORT_CHECK = r"(?<![\w.])(?:aioclamd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOCLAMD_HELP = [
    "# aioclamd - مكتبة aioclamd للغة APL",
]

_AIOCLAMD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aioclamd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOCLAMD_CONSTS:
        return AIOCLAMD_CONSTS[word]
    if word in AIOCLAMD_FUNCS:
        return AIOCLAMD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOCLAMD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOCLAMD_TOKEN.sub(_aioclamd_replace, text)
