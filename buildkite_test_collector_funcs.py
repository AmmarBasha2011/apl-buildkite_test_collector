"""مولّد تلقائياً — مكتبة buildkite_test_collector لـ APL.

مكتبة buildkite_test_collector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية buildkite_test_collector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUILDKITE_TEST_COLLECTOR_FUNCS = {
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_بيتيست_رونتيست_لوجريبورت": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.pytest_runtest_logreport",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_بيتيست_رونتيست_لوجستارت": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.pytest_runtest_logstart",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_بيتيست_رونتيست_لوجفينيش": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.pytest_runtest_logfinish",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_بيتيست_رونتيست_ماكيريبورت": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.pytest_runtest_makereport",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_بيتيست_كوليكتريبورت": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.pytest_collectreport",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.pytest_collection_modifyitems",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_حدّث_تيست_نتيجة": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.update_test_result",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_ساف_بيلود_اس_جسون": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.save_payload_as_json",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_بويلدكيت_بلوجين_فيناليز_تيست": "buildkite_test_collector.pytest_plugin.buildkite_plugin.BuildkitePlugin.finalize_test",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بيتيست_ادهوكس": "buildkite_test_collector.pytest_plugin.pytest_addhooks",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بيتيست_ادوبتيون": "buildkite_test_collector.pytest_plugin.pytest_addoption",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بيتيست_تيستنوديدون": "buildkite_test_collector.pytest_plugin.pytest_testnodedown",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بيتيست_كونفيجور": "buildkite_test_collector.pytest_plugin.pytest_configure",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بيتيست_ونكونفيجور": "buildkite_test_collector.pytest_plugin.pytest_unconfigure",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_سبان_كوليكتور_سبان_كوليكتور": "buildkite_test_collector.pytest_plugin.span_collector.SpanCollector",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_سبان_كوليكتور_سبان_كوليكتور_ريكورد": "buildkite_test_collector.pytest_plugin.span_collector.SpanCollector.record",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_سبان_كوليكتور_سبان_كوليكتور_كورينت_تيست": "buildkite_test_collector.pytest_plugin.span_collector.SpanCollector.current_test",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_سبان_كوليكتور_سبان_كوليكتور_ميسور": "buildkite_test_collector.pytest_plugin.span_collector.SpanCollector.measure",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_فيلور_ريسونس_فيلور_ريسونس": "buildkite_test_collector.pytest_plugin.failure_reasons.failure_reasons",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_لوجير_سيتوب_لوجير": "buildkite_test_collector.pytest_plugin.logger.setup_logger",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_O_تيل_إعداد": "buildkite_test_collector.pytest_plugin.otel.config.OTelConfig",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_O_تيل_إعداد_ريكويستيد": "buildkite_test_collector.pytest_plugin.otel.config.OTelConfig.requested",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_O_تيل_إعداد_فروم_ينف": "buildkite_test_collector.pytest_plugin.otel.config.OTelConfig.from_env",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_جسون_فالباك_اوتكوم": "buildkite_test_collector.pytest_plugin.otel.config.json_fallback_outcome",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_سبان_بروسيسور_سيزيس": "buildkite_test_collector.pytest_plugin.otel.config.span_processor_sizes",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_شغّل_مفتاح_هل_فاليد": "buildkite_test_collector.pytest_plugin.otel.config.run_key_is_valid",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_استثناء_يفينتس": "buildkite_test_collector.pytest_plugin.otel.attributes.exception_events",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_برودوسير_ريساورك_اتريبوتيس": "buildkite_test_collector.pytest_plugin.otel.attributes.producer_resource_attributes",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_تاج_اتريبوتيس": "buildkite_test_collector.pytest_plugin.otel.attributes.tag_attributes",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_ترونكات": "buildkite_test_collector.pytest_plugin.otel.attributes.truncate",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_تيست_اتريبوتيس": "buildkite_test_collector.pytest_plugin.otel.attributes.test_attributes",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_تيست_تاج_اتريبوتيس": "buildkite_test_collector.pytest_plugin.otel.attributes.test_tag_attributes",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_تيست_كاس_اسم": "buildkite_test_collector.pytest_plugin.otel.attributes.test_case_name",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_سطر_رقم": "buildkite_test_collector.pytest_plugin.otel.attributes.line_number",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_سكروب_وتف_8": "buildkite_test_collector.pytest_plugin.otel.attributes.scrub_utf8",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_سي_بيبيلين_شغّل": "buildkite_test_collector.pytest_plugin.otel.attributes.ci_pipeline_run",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_شغّل_اتريبوتيس": "buildkite_test_collector.pytest_plugin.otel.attributes.run_attributes",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_فيلور_ريسون": "buildkite_test_collector.pytest_plugin.otel.attributes.failure_reason",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_نتيجة_ستاتوس": "buildkite_test_collector.pytest_plugin.otel.attributes.result_status",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_انوتات": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.annotate",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_بيتيست_رونتيست_استدعاء": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.pytest_runtest_call",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_بيتيست_رونتيست_بروتوكول": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.pytest_runtest_protocol",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_بيتيست_رونتيست_تيردون": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.pytest_runtest_teardown",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_بيتيست_رونتيست_سيتوب": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.pytest_runtest_setup",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_بيتيست_رونتيست_لوجستارت": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.pytest_runtest_logstart",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_بيتيست_سيسيونستارت": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.pytest_sessionstart",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_بيتيست_سيسيونفينيش": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.pytest_sessionfinish",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_بيتيست_ونكونفيجور": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.pytest_unconfigure",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_ريبورت": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.report",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_O_تيل_بلوجين_فيناليزيد": "buildkite_test_collector.pytest_plugin.otel.plugin.OTelPlugin.finalized",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_بويلد": "buildkite_test_collector.pytest_plugin.otel.plugin.build",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_ريبورت_وركير_لوسيس": "buildkite_test_collector.pytest_plugin.otel.plugin.report_worker_losses",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_ريكورد_وركير_ستاتوس": "buildkite_test_collector.pytest_plugin.otel.plugin.record_worker_status",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_هيلد_وارنينجس": "buildkite_test_collector.pytest_plugin.otel.plugin.HeldWarnings",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_هيلد_وارنينجس_ريليس": "buildkite_test_collector.pytest_plugin.otel.plugin.HeldWarnings.release",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_هيلد_وارنينجس_صفّي": "buildkite_test_collector.pytest_plugin.otel.plugin.HeldWarnings.filter",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_اتاتش_تيست_سبان": "buildkite_test_collector.pytest_plugin.otel.spans.attach_test_span",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_انوتات": "buildkite_test_collector.pytest_plugin.otel.spans.annotate",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_بدء_تيست_سبان": "buildkite_test_collector.pytest_plugin.otel.spans.start_test_span",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_بدء_فاس_سبان": "buildkite_test_collector.pytest_plugin.otel.spans.start_phase_span",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_ديتاتش": "buildkite_test_collector.pytest_plugin.otel.spans.detach",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_فينيش_تيست_سبان": "buildkite_test_collector.pytest_plugin.otel.spans.finish_test_span",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_فينيش_فاس_سبان": "buildkite_test_collector.pytest_plugin.otel.spans.finish_phase_span",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_كورينت_تيست_سبان": "buildkite_test_collector.pytest_plugin.otel.spans.current_test_span",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_وال_كلوك_نس": "buildkite_test_collector.pytest_plugin.otel.spans.wall_clock_ns",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_هوكسبيك_بيتيست_بويلدكيت_وتيل_سبان_صفّي": "buildkite_test_collector.pytest_plugin.otel.hookspec.pytest_buildkite_otel_span_filter",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_وارن_فيلور": "buildkite_test_collector.pytest_plugin.otel.warn_failure",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_بروفيدير_ريفوسال_واتش": "buildkite_test_collector.pytest_plugin.otel.export.ProviderRefusalWatch",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_بروفيدير_ريفوسال_واتش_صفّي": "buildkite_test_collector.pytest_plugin.otel.export.ProviderRefusalWatch.filter",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تدفق_اكاونتينج": "buildkite_test_collector.pytest_plugin.otel.export.StreamAccounting",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تدفق_اكاونتينج_بيندينج": "buildkite_test_collector.pytest_plugin.otel.export.StreamAccounting.pending",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تدفق_اكاونتينج_دروبيد": "buildkite_test_collector.pytest_plugin.otel.export.StreamAccounting.dropped",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تشيلد_سبان_فورواردير": "buildkite_test_collector.pytest_plugin.otel.export.ChildSpanForwarder",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تشيلد_سبان_فورواردير_شوتدون": "buildkite_test_collector.pytest_plugin.otel.export.ChildSpanForwarder.shutdown",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تشيلد_سبان_فورواردير_عند_بدء": "buildkite_test_collector.pytest_plugin.otel.export.ChildSpanForwarder.on_start",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تشيلد_سبان_فورواردير_عند_نهاية": "buildkite_test_collector.pytest_plugin.otel.export.ChildSpanForwarder.on_end",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تشيلد_سبان_فورواردير_فورك_فلوش": "buildkite_test_collector.pytest_plugin.otel.export.ChildSpanForwarder.force_flush",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_جوب_سبان_لينكس": "buildkite_test_collector.pytest_plugin.otel.export.job_span_links",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_ريكورد_بدء_فيلور": "buildkite_test_collector.pytest_plugin.otel.export.record_start_failure",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_ريكوردينج_سيسيون": "buildkite_test_collector.pytest_plugin.otel.export.RecordingSession",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_ريكوردينج_سيسيون_سيند": "buildkite_test_collector.pytest_plugin.otel.export.RecordingSession.send",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_سبان_صفّي": "buildkite_test_collector.pytest_plugin.otel.export.SpanFilter",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_سبان_صفّي_اكسيبت": "buildkite_test_collector.pytest_plugin.otel.export.SpanFilter.accept",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_سيكور_عشوائي_يد_جينيراتور": "buildkite_test_collector.pytest_plugin.otel.export.SecureRandomIdGenerator",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_سيكور_عشوائي_يد_جينيراتور_جينيرات_تراك_يد": "buildkite_test_collector.pytest_plugin.otel.export.SecureRandomIdGenerator.generate_trace_id",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_سيكور_عشوائي_يد_جينيراتور_جينيرات_سبان_يد": "buildkite_test_collector.pytest_plugin.otel.export.SecureRandomIdGenerator.generate_span_id",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_سيكور_عشوائي_يد_جينيراتور_هل_تراك_يد_عشوائي": "buildkite_test_collector.pytest_plugin.otel.export.SecureRandomIdGenerator.is_trace_id_random",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_شوتدون": "buildkite_test_collector.pytest_plugin.otel.export.shutdown",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_فورك_فلوش": "buildkite_test_collector.pytest_plugin.otel.export.force_flush",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_كاونتينج_باتش_سبان_بروسيسور": "buildkite_test_collector.pytest_plugin.otel.export.CountingBatchSpanProcessor",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_كاونتينج_باتش_سبان_بروسيسور_عند_نهاية": "buildkite_test_collector.pytest_plugin.otel.export.CountingBatchSpanProcessor.on_end",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_كاونتينج_يكسبورتير": "buildkite_test_collector.pytest_plugin.otel.export.CountingExporter",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_كاونتينج_يكسبورتير_شوتدون": "buildkite_test_collector.pytest_plugin.otel.export.CountingExporter.shutdown",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_كاونتينج_يكسبورتير_يكسبورت": "buildkite_test_collector.pytest_plugin.otel.export.CountingExporter.export",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_كورينت": "buildkite_test_collector.pytest_plugin.otel.export.current",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_كونفيجور": "buildkite_test_collector.pytest_plugin.otel.export.configure",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_ميسينج_تيست_سبانس": "buildkite_test_collector.pytest_plugin.otel.export.missing_test_spans",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_وارن_يف_بروفيدير_ريفوسيد": "buildkite_test_collector.pytest_plugin.otel.export.warn_if_provider_refused",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_يكسبورت_حالة": "buildkite_test_collector.pytest_plugin.otel.export.ExportState",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_يكسبورت_حالة_تيست_تراسير": "buildkite_test_collector.pytest_plugin.otel.export.ExportState.test_tracer",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_يكسبورت_حالة_فاس_تراسير": "buildkite_test_collector.pytest_plugin.otel.export.ExportState.phase_tracer",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_بيتيست_رونير": "buildkite_test_collector.pytest_runner.PytestRunner",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_بيتيست_رونير_بيتيست_رونتيستلوب": "buildkite_test_collector.pytest_runner.PytestRunner.pytest_runtestloop",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_بيتيست_رونير_بيتيست_كوليكتيون": "buildkite_test_collector.pytest_runner.PytestRunner.pytest_collection",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_بيتيست_رونير_بيتيست_كونفيجور": "buildkite_test_collector.pytest_runner.PytestRunner.pytest_configure",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_رونير_خطأ": "buildkite_test_collector.pytest_runner.RunnerError",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_كلينت": "buildkite_test_collector.pytest_runner.Client",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_كلينت_ريكويست": "buildkite_test_collector.pytest_runner.Client.request",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_مين": "buildkite_test_collector.pytest_runner.main",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_شغّل_ينف_شغّل_ينف": "buildkite_test_collector.collector.run_env.RunEnv",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_شغّل_ينف_شغّل_ينف_اس_جسون": "buildkite_test_collector.collector.run_env.RunEnv.as_json",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_شغّل_ينف_شغّل_ينف_بويلدير": "buildkite_test_collector.collector.run_env.RunEnvBuilder",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_شغّل_ينف_شغّل_ينف_بويلدير_بويلد": "buildkite_test_collector.collector.run_env.RunEnvBuilder.build",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_شغّل_ينف_شغّل_ينف_بويلدير_وركير_يد_تاج": "buildkite_test_collector.collector.run_env.RunEnvBuilder.worker_id_tag",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_ينستانت_ينستانت": "buildkite_test_collector.collector.instant.Instant",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_ينستانت_ينستانت_نو": "buildkite_test_collector.collector.instant.Instant.now",
}

BUILDKITE_TEST_COLLECTOR_CONSTS = {
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_OTEL_بلوجين_NAME": "buildkite_test_collector.pytest_plugin.OTEL_PLUGIN_NAME",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_بويلدكيت_بلوجين_TYPE_تشيكينج": "buildkite_test_collector.pytest_plugin.buildkite_plugin.TYPE_CHECKING",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_CHILD_SPAN_BATCH_SIZE_ENV": "buildkite_test_collector.pytest_plugin.otel.config.CHILD_SPAN_BATCH_SIZE_ENV",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_CHILD_SPAN_QUEUE_SIZE_ENV": "buildkite_test_collector.pytest_plugin.otel.config.CHILD_SPAN_QUEUE_SIZE_ENV",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_ENV_OTLP_TOKEN": "buildkite_test_collector.pytest_plugin.otel.config.ENV_OTLP_TOKEN",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_ENV_اناليتيكس_TOKEN": "buildkite_test_collector.pytest_plugin.otel.config.ENV_ANALYTICS_TOKEN",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_ENV_ينابليد": "buildkite_test_collector.pytest_plugin.otel.config.ENV_ENABLED",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_ENV_يندبوينت": "buildkite_test_collector.pytest_plugin.otel.config.ENV_ENDPOINT",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_SPAN_بروسيسور_SIZE_LIMIT": "buildkite_test_collector.pytest_plugin.otel.config.SPAN_PROCESSOR_SIZE_LIMIT",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_TEST_SPAN_BATCH_SIZE_ENV": "buildkite_test_collector.pytest_plugin.otel.config.TEST_SPAN_BATCH_SIZE_ENV",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_TEST_SPAN_QUEUE_SIZE_ENV": "buildkite_test_collector.pytest_plugin.otel.config.TEST_SPAN_QUEUE_SIZE_ENV",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_إعداد_افتراضي_يندبوينت": "buildkite_test_collector.pytest_plugin.otel.config.DEFAULT_ENDPOINT",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_NAME_اتريبوت": "buildkite_test_collector.pytest_plugin.otel.attributes.NAME_ATTRIBUTE",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_RUN_KEY_اتريبوت": "buildkite_test_collector.pytest_plugin.otel.attributes.RUN_KEY_ATTRIBUTE",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_SCOPE_اتريبوت": "buildkite_test_collector.pytest_plugin.otel.attributes.SCOPE_ATTRIBUTE",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_TAG_اتريبوت_بريفيكس": "buildkite_test_collector.pytest_plugin.otel.attributes.TAG_ATTRIBUTE_PREFIX",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_TEST_رونير": "buildkite_test_collector.pytest_plugin.otel.attributes.TEST_RUNNER",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_استثناء_ستاكتراك_MAX_طول": "buildkite_test_collector.pytest_plugin.otel.attributes.EXCEPTION_STACKTRACE_MAX_LENGTH",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_استثناء_ميساج_MAX_طول": "buildkite_test_collector.pytest_plugin.otel.attributes.EXCEPTION_MESSAGE_MAX_LENGTH",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_فيرسيون": "buildkite_test_collector.pytest_plugin.otel.attributes.VERSION",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_فيلور_ريسون_MAX_طول": "buildkite_test_collector.pytest_plugin.otel.attributes.FAILURE_REASON_MAX_LENGTH",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_كوليكتور_NAME": "buildkite_test_collector.pytest_plugin.otel.attributes.COLLECTOR_NAME",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_نتيجة_UNSET": "buildkite_test_collector.pytest_plugin.otel.attributes.RESULT_UNSET",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_نتيجة_اتريبوت": "buildkite_test_collector.pytest_plugin.otel.attributes.RESULT_ATTRIBUTE",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_يكسيكوتيون_VIA": "buildkite_test_collector.pytest_plugin.otel.attributes.EXECUTION_VIA",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_اتريبوتيس_يكسيكوتيون_VIA_اتريبوت": "buildkite_test_collector.pytest_plugin.otel.attributes.EXECUTION_VIA_ATTRIBUTE",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_SPAN_صفّي_HOOK": "buildkite_test_collector.pytest_plugin.otel.plugin.SPAN_FILTER_HOOK",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_TYPE_تشيكينج": "buildkite_test_collector.pytest_plugin.otel.plugin.TYPE_CHECKING",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_بلوجين_وركير_ستاتوس_KEY": "buildkite_test_collector.pytest_plugin.otel.plugin.WORKER_STATUS_KEY",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_TEST_SPAN_NAME": "buildkite_test_collector.pytest_plugin.otel.spans.TEST_SPAN_NAME",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_انوتاتيون_EVENT": "buildkite_test_collector.pytest_plugin.otel.spans.ANNOTATION_EVENT",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_انوتاتيون_اتريبوت": "buildkite_test_collector.pytest_plugin.otel.spans.ANNOTATION_ATTRIBUTE",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_يكسيكوتيون_KEY": "buildkite_test_collector.pytest_plugin.otel.spans.EXECUTION_KEY",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_سبانس_يكسيكوتيون_SPAN_KEY": "buildkite_test_collector.pytest_plugin.otel.spans.EXECUTION_SPAN_KEY",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_CHILD_SPAN_ستشيدول_DELAY_ميليسيكوندس": "buildkite_test_collector.pytest_plugin.otel.export.CHILD_SPAN_SCHEDULE_DELAY_MILLISECONDS",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_RUN_KEY_هيدير": "buildkite_test_collector.pytest_plugin.otel.export.RUN_KEY_HEADER",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_SDK_ديسابليد_ENV": "buildkite_test_collector.pytest_plugin.otel.export.SDK_DISABLED_ENV",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_SPAN_تدفق_هيدير": "buildkite_test_collector.pytest_plugin.otel.export.SPAN_STREAM_HEADER",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_TEST_SPAN_ستشيدول_DELAY_ميليسيكوندس": "buildkite_test_collector.pytest_plugin.otel.export.TEST_SPAN_SCHEDULE_DELAY_MILLISECONDS",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_بروسيسور_مهلة_ثوانٍ": "buildkite_test_collector.pytest_plugin.otel.export.PROCESSOR_TIMEOUT_SECONDS",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_بروفيدير_ريفوسال_واتش_ريفوسال": "buildkite_test_collector.pytest_plugin.otel.export.ProviderRefusalWatch.REFUSAL",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_تراسير_NAME": "buildkite_test_collector.pytest_plugin.otel.export.TRACER_NAME",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_فيرسيون": "buildkite_test_collector.pytest_plugin.otel.export.VERSION",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_يكسبورت_مهلة_ميليسيكوندس": "buildkite_test_collector.pytest_plugin.otel.export.EXPORT_TIMEOUT_MILLISECONDS",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_يكسبورتير_ديستريبوتيون": "buildkite_test_collector.pytest_plugin.otel.export.EXPORTER_DISTRIBUTION",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_يكسيكوتيون_KEY": "buildkite_test_collector.pytest_plugin.otel.export.EXECUTION_KEY",
    "بويلدكيت_تيست_كوليكتور_بيتيست_بلوجين_وتيل_يكسبورت_يكسيكوتيون_SPAN_KEY": "buildkite_test_collector.pytest_plugin.otel.export.EXECUTION_SPAN_KEY",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_ريبورت_فورمات": "buildkite_test_collector.pytest_runner.REPORT_FORMAT",
    "بويلدكيت_تيست_كوليكتور_بيتيست_رونير_سوكيت_ENV": "buildkite_test_collector.pytest_runner.SOCKET_ENV",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_شغّل_ينف_TEST_رونير": "buildkite_test_collector.collector.run_env.TEST_RUNNER",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_شغّل_ينف_فيرسيون": "buildkite_test_collector.collector.run_env.VERSION",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_شغّل_ينف_كوليكتور_NAME": "buildkite_test_collector.collector.run_env.COLLECTOR_NAME",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_كونستانتس_TEST_رونير": "buildkite_test_collector.collector.constants.TEST_RUNNER",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_كونستانتس_ديستريبوتيون_NAME": "buildkite_test_collector.collector.constants.DISTRIBUTION_NAME",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_كونستانتس_فيرسيون": "buildkite_test_collector.collector.constants.VERSION",
    "بويلدكيت_تيست_كوليكتور_كوليكتور_كونستانتس_كوليكتور_NAME": "buildkite_test_collector.collector.constants.COLLECTOR_NAME",
}

IMPORT_MODULES = ['buildkite_test_collector', 'buildkite_test_collector.collector.constants', 'buildkite_test_collector.collector.instant', 'buildkite_test_collector.collector.run_env', 'buildkite_test_collector.pytest_plugin', 'buildkite_test_collector.pytest_plugin.buildkite_plugin', 'buildkite_test_collector.pytest_plugin.failure_reasons', 'buildkite_test_collector.pytest_plugin.logger', 'buildkite_test_collector.pytest_plugin.otel', 'buildkite_test_collector.pytest_plugin.otel.attributes', 'buildkite_test_collector.pytest_plugin.otel.config', 'buildkite_test_collector.pytest_plugin.otel.export', 'buildkite_test_collector.pytest_plugin.otel.hookspec', 'buildkite_test_collector.pytest_plugin.otel.plugin', 'buildkite_test_collector.pytest_plugin.otel.spans', 'buildkite_test_collector.pytest_plugin.span_collector', 'buildkite_test_collector.pytest_runner']
IMPORT_CHECK = r"(?<![\w.])(?:buildkite_test_collector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUILDKITE_TEST_COLLECTOR_HELP = [
    "# buildkite_test_collector - مكتبة buildkite_test_collector للغة APL",
]

_BUILDKITE_TEST_COLLECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _buildkite_test_collector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUILDKITE_TEST_COLLECTOR_CONSTS:
        return BUILDKITE_TEST_COLLECTOR_CONSTS[word]
    if word in BUILDKITE_TEST_COLLECTOR_FUNCS:
        return BUILDKITE_TEST_COLLECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUILDKITE_TEST_COLLECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUILDKITE_TEST_COLLECTOR_TOKEN.sub(_buildkite_test_collector_replace, text)
