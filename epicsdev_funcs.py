"""مولّد تلقائياً — مكتبة epicsdev لـ APL.

مكتبة epicsdev للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية epicsdev، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EPICSDEV_FUNCS = {
    "يبيكسديف_بوتلوج_C": "epicsdev.putlog.C_",
    "يبيكسديف_بوتلوج_ضبط_فرّغ": "epicsdev.putlog.set_dump",
    "يبيكسديف_بوتلوج_مي_PV_ديفس": "epicsdev.putlog.myPVDefs",
    "يبيكسديف_بوتلوج_مين": "epicsdev.putlog.main",
    "يبيكسديف_يبيكسديف_C": "epicsdev.epicsdev.C_",
    "يبيكسديف_يبيكسديف_C_سيرفير_حالة_تشانجيد": "epicsdev.epicsdev.C_.serverStateChanged",
    "يبيكسديف_يبيكسديف_إنشاء_P_فس": "epicsdev.epicsdev.create_PVs",
    "يبيكسديف_يبيكسديف_إنشاء_بف_ديفس": "epicsdev.epicsdev.create_pvDefs",
    "يبيكسديف_يبيكسديف_اكتب_ذاكرة_مؤقتة": "epicsdev.epicsdev.write_cache",
    "يبيكسديف_يبيكسديف_برينت": "epicsdev.epicsdev.printe",
    "يبيكسديف_يبيكسديف_برينتف": "epicsdev.epicsdev.printv",
    "يبيكسديف_يبيكسديف_برينتف_2": "epicsdev.epicsdev.printvv",
    "يبيكسديف_يبيكسديف_برينتف_3": "epicsdev.epicsdev.printv3",
    "يبيكسديف_يبيكسديف_برينتو": "epicsdev.epicsdev.printw",
    "يبيكسديف_يبيكسديف_برينتي": "epicsdev.epicsdev.printi",
    "يبيكسديف_يبيكسديف_بف": "epicsdev.epicsdev.pvv",
    "يبيكسديف_يبيكسديف_بفوبج": "epicsdev.epicsdev.pvobj",
    "يبيكسديف_يبيكسديف_بوبليش": "epicsdev.epicsdev.publish",
    "يبيكسديف_يبيكسديف_جلب_اكتيف_تكب_كونيكتيونس": "epicsdev.epicsdev.get_active_tcp_connections",
    "يبيكسديف_يبيكسديف_سيرفير_حالة": "epicsdev.epicsdev.serverState",
    "يبيكسديف_يبيكسديف_ضبط_سيرفير": "epicsdev.epicsdev.set_server",
    "يبيكسديف_يبيكسديف_ضبط_فيربوس": "epicsdev.epicsdev.set_verbose",
    "يبيكسديف_يبيكسديف_كلينوب_سيرفير": "epicsdev.epicsdev.cleanup_server",
    "يبيكسديف_يبيكسديف_نوم": "epicsdev.epicsdev.sleep",
    "يبيكسديف_يبيكسديف_ينيت_سيرفير": "epicsdev.epicsdev.init_server",
    "يبيكسديف_يبيكسديف_ينيت_يبيكسديف": "epicsdev.epicsdev.init_epicsdev",
}

EPICSDEV_CONSTS = {
    "يبيكسديف_يبيكسديف_هوستنام": "epicsdev.epicsdev.HOSTNAME",
}

IMPORT_MODULES = ['epicsdev', 'epicsdev.epicsdev', 'epicsdev.putlog']
IMPORT_CHECK = r"(?<![\w.])(?:epicsdev)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EPICSDEV_HELP = [
    "# epicsdev - مكتبة epicsdev للغة APL",
]

_EPICSDEV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _epicsdev_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EPICSDEV_CONSTS:
        return EPICSDEV_CONSTS[word]
    if word in EPICSDEV_FUNCS:
        return EPICSDEV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EPICSDEV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EPICSDEV_TOKEN.sub(_epicsdev_replace, text)
