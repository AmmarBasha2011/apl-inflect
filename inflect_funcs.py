"""مولّد تلقائياً — مكتبة inflect لـ APL.

الجمع والأرقام الإنجليزية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inflect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFLECT_FUNCS = {
    "انفليكت_باد_تشونكينج_خيار_خطأ": "inflect.BadChunkingOptionError",
    "انفليكت_باد_جيندير_خطأ": "inflect.BadGenderError",
    "انفليكت_باد_رك_ملف_خطأ": "inflect.BadRcFileError",
    "انفليكت_باد_نوم_قيمة_خطأ": "inflect.BadNumValueError",
    "انفليكت_باد_وسير_ديفينيد_باتيرن_خطأ": "inflect.BadUserDefinedPatternError",
    "انفليكت_بيسيز": "inflect.bysize",
    "انفليكت_جلب_سي_برون": "inflect.get_si_pron",
    "انفليكت_جوينستيم": "inflect.joinstem",
    "انفليكت_كلمات": "inflect.Words",
    "انفليكت_كلمة": "inflect.Word",
    "انفليكت_ماك_بل_سي_ليستس": "inflect.make_pl_si_lists",
    "انفليكت_نوم_اوت_من_مدى_خطأ": "inflect.NumOutOfRangeError",
    "انفليكت_ونكنون_كلاسيكال_نمط_خطأ": "inflect.UnknownClassicalModeError",
    "انفليكت_ينجين": "inflect.engine",
    "انفليكت_ينجين_ا": "inflect.engine.a",
    "انفليكت_ينجين_اربط": "inflect.engine.join",
    "انفليكت_ينجين_ان": "inflect.engine.an",
    "انفليكت_ينجين_بريسينت_بارتيسيبل": "inflect.engine.present_participle",
    "انفليكت_ينجين_بلورال": "inflect.engine.plural",
    "انفليكت_ينجين_بلورال_ادج": "inflect.engine.plural_adj",
    "انفليكت_ينجين_بلورال_فيرب": "inflect.engine.plural_verb",
    "انفليكت_ينجين_بلورال_ناون": "inflect.engine.plural_noun",
    "انفليكت_ينجين_بوستبروسيس": "inflect.engine.postprocess",
    "انفليكت_ينجين_ترتيبي": "inflect.engine.ordinal",
    "انفليكت_ينجين_تشيكبات": "inflect.engine.checkpat",
    "انفليكت_ينجين_تشيكباتبلورال": "inflect.engine.checkpatplural",
    "انفليكت_ينجين_تينسوب": "inflect.engine.tensub",
    "انفليكت_ينجين_تينفن": "inflect.engine.tenfn",
    "انفليكت_ينجين_جلب_عدد": "inflect.engine.get_count",
    "انفليكت_ينجين_جمّع_1_بسوب": "inflect.engine.group1bsub",
    "انفليكت_ينجين_جمّع_1_سوب": "inflect.engine.group1sub",
    "انفليكت_ينجين_جمّع_2_سوب": "inflect.engine.group2sub",
    "انفليكت_ينجين_جمّع_3_سوب": "inflect.engine.group3sub",
    "انفليكت_ينجين_جيندير": "inflect.engine.gender",
    "انفليكت_ينجين_ديفا": "inflect.engine.defa",
    "انفليكت_ينجين_ديفادج": "inflect.engine.defadj",
    "انفليكت_ينجين_ديفان": "inflect.engine.defan",
    "انفليكت_ينجين_ديفناون": "inflect.engine.defnoun",
    "انفليكت_ينجين_ديفيرب": "inflect.engine.defverb",
    "انفليكت_ينجين_رقم_إلى_كلمات": "inflect.engine.number_to_words",
    "انفليكت_ينجين_رقم_إلى_كورينسي": "inflect.engine.number_to_currency",
    "انفليكت_ينجين_سينجولار_ناون": "inflect.engine.singular_noun",
    "انفليكت_ينجين_قسّم_كلمة": "inflect.engine.partition_word",
    "انفليكت_ينجين_كلاسيكال": "inflect.engine.classical",
    "انفليكت_ينجين_كومبار": "inflect.engine.compare",
    "انفليكت_ينجين_كومبار_ادجس": "inflect.engine.compare_adjs",
    "انفليكت_ينجين_كومبار_فيربس": "inflect.engine.compare_verbs",
    "انفليكت_ينجين_كومبار_ناونس": "inflect.engine.compare_nouns",
    "انفليكت_ينجين_ميلفن": "inflect.engine.millfn",
    "انفليكت_ينجين_نو": "inflect.engine.no",
    "انفليكت_ينجين_نوم": "inflect.engine.num",
    "انفليكت_ينجين_هوندسوب": "inflect.engine.hundsub",
    "انفليكت_ينجين_هوندفن": "inflect.engine.hundfn",
    "انفليكت_ينجين_ود_طابق": "inflect.engine.ud_match",
    "انفليكت_ينجين_ونيتسوب": "inflect.engine.unitsub",
    "انفليكت_ينجين_ونيتفن": "inflect.engine.unitfn",
    "انفليكت_ينجين_ينفليكت": "inflect.engine.inflect",
    "انفليكت_ينجين_ينورد": "inflect.engine.enword",
    "انفليكت_ينكلوس": "inflect.enclose",
}

INFLECT_CONSTS = {
    "انفليكت_ROUND_HALF_UP": "inflect.ROUND_HALF_UP",
}

IMPORT_MODULES = ['inflect']
IMPORT_CHECK = r"(?<![\w.])(?:inflect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFLECT_HELP = [
    "# inflect - الجمع والأرقام الإنجليزية",
]

_INFLECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inflect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFLECT_CONSTS:
        return INFLECT_CONSTS[word]
    if word in INFLECT_FUNCS:
        return INFLECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFLECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFLECT_TOKEN.sub(_inflect_replace, text)
