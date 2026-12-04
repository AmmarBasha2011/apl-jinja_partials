"""مولّد تلقائياً — مكتبة jinja_partials لـ APL.

مكتبة jinja_partials للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jinja_partials، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JINJA_PARTIALS_FUNCS = {
    "جينجا_بارتيالس_بارتيالس_استثناء": "jinja_partials.PartialsException",
    "جينجا_بارتيالس_بارتيالس_جينجا_يكستينسيون": "jinja_partials.PartialsJinjaExtension",
    "جينجا_بارتيالس_جينيرات_ريندير_بارتيال": "jinja_partials.generate_render_partial",
    "جينجا_بارتيالس_ريجيستير_ستارليت_يكستينسيونس": "jinja_partials.register_starlette_extensions",
    "جينجا_بارتيالس_ريجيستير_فاستابي_يكستينسيونس": "jinja_partials.register_fastapi_extensions",
    "جينجا_بارتيالس_ريجيستير_كوارت_يكستينسيونس": "jinja_partials.register_quart_extensions",
    "جينجا_بارتيالس_ريجيستير_يكستينسيونس": "jinja_partials.register_extensions",
    "جينجا_بارتيالس_ريجيستير_ينفيرونمينت": "jinja_partials.register_environment",
    "جينجا_بارتيالس_ريندير_بارتيال": "jinja_partials.render_partial",
}

JINJA_PARTIALS_CONSTS = {
    "جينجا_بارتيالس_MAX_نيستيد_رينديرس": "jinja_partials.MAX_NESTED_RENDERS",
    "جينجا_بارتيالس_TYPE_تشيكينج": "jinja_partials.TYPE_CHECKING",
}

IMPORT_MODULES = ['jinja_partials']
IMPORT_CHECK = r"(?<![\w.])(?:jinja_partials)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JINJA_PARTIALS_HELP = [
    "# jinja_partials - مكتبة jinja_partials للغة APL",
]

_JINJA_PARTIALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jinja_partials_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JINJA_PARTIALS_CONSTS:
        return JINJA_PARTIALS_CONSTS[word]
    if word in JINJA_PARTIALS_FUNCS:
        return JINJA_PARTIALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JINJA_PARTIALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JINJA_PARTIALS_TOKEN.sub(_jinja_partials_replace, text)
