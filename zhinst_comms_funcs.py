"""مولّد تلقائياً — مكتبة zhinst_comms لـ APL.

مكتبة zhinst للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zhinst، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZHINST_COMMS_FUNCS = {
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل": "zhinst.timing_models.output_models.HDAWGChannelModel",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل_جلب_سيجاوت_تأخير_حد": "zhinst.timing_models.output_models.HDAWGChannelModel.get_sigout_delay_limit",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل_جلب_لاتينسي": "zhinst.timing_models.output_models.HDAWGChannelModel.get_latency",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل": "zhinst.timing_models.output_models.QAChannelOutModel",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل_جلب_سيجاوت_تأخير_حد": "zhinst.timing_models.output_models.QAChannelOutModel.get_sigout_delay_limit",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل_جلب_لاتينسي": "zhinst.timing_models.output_models.QAChannelOutModel.get_latency",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل": "zhinst.timing_models.output_models.SGChannelModel",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل_جلب_سيجاوت_تأخير_حد": "zhinst.timing_models.output_models.SGChannelModel.get_sigout_delay_limit",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل_جلب_لاتينسي": "zhinst.timing_models.output_models.SGChannelModel.get_latency",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_اليجنمينت_سيتينجس": "zhinst.timing_models.output_models.AlignmentSettings",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_بريكومبينساتيون_كونف": "zhinst.timing_models.output_models.PrecompensationConf",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_يكواليز_بليزيرو_سامبليس": "zhinst.timing_models.output_models.equalize_playzero_samples",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط": "zhinst.timing_models.feedback_model.PQSCMode",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع": "zhinst.timing_models.feedback_model.QAType",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_سيستيم_ديسكريبتيون": "zhinst.timing_models.feedback_model.QCCSSystemDescription",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_فيدباك_موديل": "zhinst.timing_models.feedback_model.QCCSFeedbackModel",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_فيدباك_موديل_جلب_لاتينسي": "zhinst.timing_models.feedback_model.QCCSFeedbackModel.get_latency",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع": "zhinst.timing_models.feedback_model.SGType",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_جلب_فيدباك_سيستيم_ديسكريبتيون": "zhinst.timing_models.feedback_model.get_feedback_system_description",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار": "zhinst.timing_models.feedback_model.FeedbackPath",
    "زهينست_تيمينج_موديلس_كومون_تريجير_ساورك": "zhinst.timing_models.common.TriggerSource",
    "زهينست_كومس_سيرفير_كابنب_سيرفير": "zhinst.comms.server.CapnpServer",
    "زهينست_كومس_سيرفير_كابنب_سيرفير_يمبل": "zhinst.comms.server.CapnpServerImpl",
    "زهينست_كومس_سيرفير_كابنب_سيرفير_يمبل_جلب_ستشيما": "zhinst.comms.server.CapnpServerImpl.get_schema",
    "زهينست_كومس_سيرفير_كابنب_ميثود": "zhinst.comms.server.capnp_method",
    "زهينست_كومس_كومبيلير_ستاندارد_يمبورتس": "zhinst.comms.compiler.standard_imports",
    "زهينست_كومس_كونتيكست_كابنب_كونتيكست": "zhinst.comms.context.CapnpContext",
    "زهينست_كومس_كونتيكست_كابنب_كونتيكست_أغلق": "zhinst.comms.context.CapnpContext.close",
    "زهينست_كومس_كونتيكست_كابنب_كونتيكست_إنشاء_بيب": "zhinst.comms.context.CapnpContext.create_pipe",
    "زهينست_كومس_كونتيكست_كابنب_كونتيكست_ريجيستير_رد_نداء": "zhinst.comms.context.CapnpContext.register_callback",
    "زهينست_كومس_كونتيكست_كابنب_كونتيكست_كونيكت": "zhinst.comms.context.CapnpContext.connect",
    "زهينست_كومس_كونتيكست_كابنب_كونتيكست_كونيكت_لابون": "zhinst.comms.context.CapnpContext.connect_labone",
    "زهينست_كومس_كونتيكست_كابنب_كونتيكست_كونيكت_ورل": "zhinst.comms.context.CapnpContext.connect_url",
    "زهينست_كومس_كونتيكست_كابنب_كونتيكست_ليستين": "zhinst.comms.context.CapnpContext.listen",
    "زهينست_كومس_كونتيكست_يملك_ستاتيك_جلب_ستشيما": "zhinst.comms.context.HasStaticGetSchema",
    "زهينست_كومس_كونتيكست_يملك_ستاتيك_جلب_ستشيما_جلب_ستشيما": "zhinst.comms.context.HasStaticGetSchema.get_schema",
}

ZHINST_COMMS_CONSTS = {
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_MIN_بليزيرو_سامبليس": "zhinst.timing_models.output_models.MIN_PLAYZERO_SAMPLES",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_بليزيرو_جرانولاريتي": "zhinst.timing_models.output_models.PLAYZERO_GRANULARITY",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_عينة_فريكوينسي": "zhinst.timing_models.output_models.SAMPLE_FREQUENCY",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط_ديكودير": "zhinst.timing_models.feedback_model.PQSCMode.DECODER",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط_ريجيستير_فوروارد": "zhinst.timing_models.feedback_model.PQSCMode.REGISTER_FORWARD",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع_SHFQA": "zhinst.timing_models.feedback_model.QAType.SHFQA",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع_SHFQC": "zhinst.timing_models.feedback_model.QAType.SHFQC",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_HDAWG": "zhinst.timing_models.feedback_model.SGType.HDAWG",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_SHFQC": "zhinst.timing_models.feedback_model.SGType.SHFQC",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_SHFSG": "zhinst.timing_models.feedback_model.SGType.SHFSG",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار_ZSYNC": "zhinst.timing_models.feedback_model.FeedbackPath.ZSYNC",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار_ينتيرنال": "zhinst.timing_models.feedback_model.FeedbackPath.INTERNAL",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_UNTIL_ريداوت_كومبليت": "zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_UNTIL_READOUT_COMPLETE",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_ينتيجراتيون_DELAY": "zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_INTEGRATION_DELAY",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_ينتيجراتيون_طول": "zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_INTEGRATION_LENGTH",
    "زهينست_تيمينج_موديلس_كومون_MIN_بليزيرو_سامبليس": "zhinst.timing_models.common.MIN_PLAYZERO_SAMPLES",
    "زهينست_تيمينج_موديلس_كومون_بليزيرو_جرانولاريتي": "zhinst.timing_models.common.PLAYZERO_GRANULARITY",
    "زهينست_تيمينج_موديلس_كومون_تريجير_ساورك_ZSYNC": "zhinst.timing_models.common.TriggerSource.ZSYNC",
    "زهينست_تيمينج_موديلس_كومون_تريجير_ساورك_ينتيرنال": "zhinst.timing_models.common.TriggerSource.INTERNAL",
    "زهينست_تيمينج_موديلس_كومون_عينة_فريكوينسي": "zhinst.timing_models.common.SAMPLE_FREQUENCY",
    "زهينست_كومس_كونتيكست_TYPE_تشيكينج": "zhinst.comms.context.TYPE_CHECKING",
}

IMPORT_MODULES = ['zhinst', 'zhinst.comms.compiler', 'zhinst.comms.context', 'zhinst.comms.server', 'zhinst.timing_models.common', 'zhinst.timing_models.feedback_model', 'zhinst.timing_models.output_models']
IMPORT_CHECK = r"(?<![\w.])(?:zhinst)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZHINST_COMMS_HELP = [
    "# zhinst_comms - مكتبة zhinst للغة APL",
]

_ZHINST_COMMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zhinst_comms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZHINST_COMMS_CONSTS:
        return ZHINST_COMMS_CONSTS[word]
    if word in ZHINST_COMMS_FUNCS:
        return ZHINST_COMMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZHINST_COMMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZHINST_COMMS_TOKEN.sub(_zhinst_comms_replace, text)
