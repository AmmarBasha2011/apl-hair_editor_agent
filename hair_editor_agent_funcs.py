"""مولّد تلقائياً — مكتبة hair_editor_agent لـ APL.

مكتبة hair_editor_agent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hair_editor_agent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HAIR_EDITOR_AGENT_FUNCS = {
    "هير_يديتور_اجينت_اجينت_هير_يديتور_اجينت": "hair_editor_agent.agent.HairEditorAgent",
    "هير_يديتور_اجينت_اجينت_هير_يديتور_اجينت_بروسيس": "hair_editor_agent.agent.HairEditorAgent.process",
    "هير_يديتور_اجينت_اجينت_هير_يديتور_اجينت_جلب_معلومات": "hair_editor_agent.agent.HairEditorAgent.get_info",
    "هير_يديتور_اجينت_لم_كلينت_LLM_كلينت": "hair_editor_agent.llm_client.LLMClient",
    "هير_يديتور_اجينت_لم_كلينت_LLM_كلينت_يديت_هير": "hair_editor_agent.llm_client.LLMClient.edit_hair",
    "هير_يديتور_اجينت_لم_كلينت_LLM_كلينت_يماج_إلى_أساس_64": "hair_editor_agent.llm_client.LLMClient.image_to_base64",
    "هير_يديتور_اجينت_يماج_وتيلس_بريبار_يماج_بيانات": "hair_editor_agent.image_utils.prepare_image_data",
    "هير_يديتور_اجينت_يماج_وتيلس_فاليدات_يماج": "hair_editor_agent.image_utils.validate_image",
}

HAIR_EDITOR_AGENT_CONSTS = {
}

IMPORT_MODULES = ['hair_editor_agent', 'hair_editor_agent.agent', 'hair_editor_agent.image_utils', 'hair_editor_agent.llm_client']
IMPORT_CHECK = r"(?<![\w.])(?:hair_editor_agent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HAIR_EDITOR_AGENT_HELP = [
    "# hair_editor_agent - مكتبة hair_editor_agent للغة APL",
]

_HAIR_EDITOR_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hair_editor_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HAIR_EDITOR_AGENT_CONSTS:
        return HAIR_EDITOR_AGENT_CONSTS[word]
    if word in HAIR_EDITOR_AGENT_FUNCS:
        return HAIR_EDITOR_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HAIR_EDITOR_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HAIR_EDITOR_AGENT_TOKEN.sub(_hair_editor_agent_replace, text)
