"""مولّد تلقائياً — مكتبة p_tqdm لـ APL.

مكتبة p_tqdm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية p_tqdm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

P_TQDM_FUNCS = {
    "ب_تقدم_ب_تقدم_ب_طبّق": "p_tqdm.p_tqdm.p_map",
    "ب_تقدم_ب_تقدم_ب_وماب": "p_tqdm.p_tqdm.p_umap",
    "ب_تقدم_ب_تقدم_ب_ويماب": "p_tqdm.p_tqdm.p_uimap",
    "ب_تقدم_ب_تقدم_ب_يماب": "p_tqdm.p_tqdm.p_imap",
    "ب_تقدم_ب_تقدم_ت_طبّق": "p_tqdm.p_tqdm.t_map",
    "ب_تقدم_ب_تقدم_ت_يماب": "p_tqdm.p_tqdm.t_imap",
}

P_TQDM_CONSTS = {
}

IMPORT_MODULES = ['p_tqdm', 'p_tqdm.p_tqdm']
IMPORT_CHECK = r"(?<![\w.])(?:p_tqdm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

P_TQDM_HELP = [
    "# p_tqdm - مكتبة p_tqdm للغة APL",
]

_P_TQDM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _p_tqdm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in P_TQDM_CONSTS:
        return P_TQDM_CONSTS[word]
    if word in P_TQDM_FUNCS:
        return P_TQDM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def P_TQDM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _P_TQDM_TOKEN.sub(_p_tqdm_replace, text)
