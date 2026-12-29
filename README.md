Last updated: 2026-12-07

# مكتبة zhinst_comms للغة APL

مكتبة zhinst للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zhinst`.

## التثبيت

```
عمار مكتبة تحميل zhinst_comms
```

أو من داخل مشروعك:

```apl
استورد zhinst
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zhinst`، فلازم تكون متسطبة:

```
pip install zhinst-comms
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 36، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل` | `zhinst.timing_models.output_models.HDAWGChannelModel` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل_جلب_سيجاوت_تأخير_حد` | `zhinst.timing_models.output_models.HDAWGChannelModel.get_sigout_delay_limit` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل_جلب_لاتينسي` | `zhinst.timing_models.output_models.HDAWGChannelModel.get_latency` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل` | `zhinst.timing_models.output_models.QAChannelOutModel` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل_جلب_سيجاوت_تأخير_حد` | `zhinst.timing_models.output_models.QAChannelOutModel.get_sigout_delay_limit` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل_جلب_لاتينسي` | `zhinst.timing_models.output_models.QAChannelOutModel.get_latency` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل` | `zhinst.timing_models.output_models.SGChannelModel` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل_جلب_سيجاوت_تأخير_حد` | `zhinst.timing_models.output_models.SGChannelModel.get_sigout_delay_limit` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل_جلب_لاتينسي` | `zhinst.timing_models.output_models.SGChannelModel.get_latency` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_اليجنمينت_سيتينجس` | `zhinst.timing_models.output_models.AlignmentSettings` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_بريكومبينساتيون_كونف` | `zhinst.timing_models.output_models.PrecompensationConf` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_يكواليز_بليزيرو_سامبليس` | `zhinst.timing_models.output_models.equalize_playzero_samples` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط` | `zhinst.timing_models.feedback_model.PQSCMode` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع` | `zhinst.timing_models.feedback_model.QAType` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_سيستيم_ديسكريبتيون` | `zhinst.timing_models.feedback_model.QCCSSystemDescription` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_فيدباك_موديل` | `zhinst.timing_models.feedback_model.QCCSFeedbackModel` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_فيدباك_موديل_جلب_لاتينسي` | `zhinst.timing_models.feedback_model.QCCSFeedbackModel.get_latency` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع` | `zhinst.timing_models.feedback_model.SGType` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_جلب_فيدباك_سيستيم_ديسكريبتيون` | `zhinst.timing_models.feedback_model.get_feedback_system_description` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار` | `zhinst.timing_models.feedback_model.FeedbackPath` | دالة |
| `زهينست_تيمينج_موديلس_كومون_تريجير_ساورك` | `zhinst.timing_models.common.TriggerSource` | دالة |
| `زهينست_كومس_سيرفير_كابنب_سيرفير` | `zhinst.comms.server.CapnpServer` | دالة |
| `زهينست_كومس_سيرفير_كابنب_سيرفير_يمبل` | `zhinst.comms.server.CapnpServerImpl` | دالة |
| `زهينست_كومس_سيرفير_كابنب_سيرفير_يمبل_جلب_ستشيما` | `zhinst.comms.server.CapnpServerImpl.get_schema` | دالة |
| `زهينست_كومس_سيرفير_كابنب_ميثود` | `zhinst.comms.server.capnp_method` | دالة |
| `زهينست_كومس_كومبيلير_ستاندارد_يمبورتس` | `zhinst.comms.compiler.standard_imports` | دالة |
| `زهينست_كومس_كونتيكست_كابنب_كونتيكست` | `zhinst.comms.context.CapnpContext` | دالة |
| `زهينست_كومس_كونتيكست_كابنب_كونتيكست_أغلق` | `zhinst.comms.context.CapnpContext.close` | دالة |
| `زهينست_كومس_كونتيكست_كابنب_كونتيكست_إنشاء_بيب` | `zhinst.comms.context.CapnpContext.create_pipe` | دالة |
| `زهينست_كومس_كونتيكست_كابنب_كونتيكست_ريجيستير_رد_نداء` | `zhinst.comms.context.CapnpContext.register_callback` | دالة |
| `زهينست_كومس_كونتيكست_كابنب_كونتيكست_كونيكت` | `zhinst.comms.context.CapnpContext.connect` | دالة |
| `زهينست_كومس_كونتيكست_كابنب_كونتيكست_كونيكت_لابون` | `zhinst.comms.context.CapnpContext.connect_labone` | دالة |
| `زهينست_كومس_كونتيكست_كابنب_كونتيكست_كونيكت_ورل` | `zhinst.comms.context.CapnpContext.connect_url` | دالة |
| `زهينست_كومس_كونتيكست_كابنب_كونتيكست_ليستين` | `zhinst.comms.context.CapnpContext.listen` | دالة |
| `زهينست_كومس_كونتيكست_يملك_ستاتيك_جلب_ستشيما` | `zhinst.comms.context.HasStaticGetSchema` | دالة |
| `زهينست_كومس_كونتيكست_يملك_ستاتيك_جلب_ستشيما_جلب_ستشيما` | `zhinst.comms.context.HasStaticGetSchema.get_schema` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_MIN_بليزيرو_سامبليس` | `zhinst.timing_models.output_models.MIN_PLAYZERO_SAMPLES` | ثابت |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_بليزيرو_جرانولاريتي` | `zhinst.timing_models.output_models.PLAYZERO_GRANULARITY` | ثابت |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_عينة_فريكوينسي` | `zhinst.timing_models.output_models.SAMPLE_FREQUENCY` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط_ديكودير` | `zhinst.timing_models.feedback_model.PQSCMode.DECODER` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط_ريجيستير_فوروارد` | `zhinst.timing_models.feedback_model.PQSCMode.REGISTER_FORWARD` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع_SHFQA` | `zhinst.timing_models.feedback_model.QAType.SHFQA` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع_SHFQC` | `zhinst.timing_models.feedback_model.QAType.SHFQC` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_HDAWG` | `zhinst.timing_models.feedback_model.SGType.HDAWG` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_SHFQC` | `zhinst.timing_models.feedback_model.SGType.SHFQC` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_SHFSG` | `zhinst.timing_models.feedback_model.SGType.SHFSG` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار_ZSYNC` | `zhinst.timing_models.feedback_model.FeedbackPath.ZSYNC` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار_ينتيرنال` | `zhinst.timing_models.feedback_model.FeedbackPath.INTERNAL` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_UNTIL_ريداوت_كومبليت` | `zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_UNTIL_READOUT_COMPLETE` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_ينتيجراتيون_DELAY` | `zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_INTEGRATION_DELAY` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_ينتيجراتيون_طول` | `zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_INTEGRATION_LENGTH` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_MIN_بليزيرو_سامبليس` | `zhinst.timing_models.common.MIN_PLAYZERO_SAMPLES` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_بليزيرو_جرانولاريتي` | `zhinst.timing_models.common.PLAYZERO_GRANULARITY` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_تريجير_ساورك_ZSYNC` | `zhinst.timing_models.common.TriggerSource.ZSYNC` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_تريجير_ساورك_ينتيرنال` | `zhinst.timing_models.common.TriggerSource.INTERNAL` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_عينة_فريكوينسي` | `zhinst.timing_models.common.SAMPLE_FREQUENCY` | ثابت |
| `زهينست_كومس_كونتيكست_TYPE_تشيكينج` | `zhinst.comms.context.TYPE_CHECKING` | ثابت |
