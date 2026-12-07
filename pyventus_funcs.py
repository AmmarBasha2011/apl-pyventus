"""مولّد تلقائياً — مكتبة pyventus لـ APL.

مكتبة pyventus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyventus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVENTUS_FUNCS = {
    "بيفينتوس_ريكتيف_سوبسكريبيرس_سوبسكريبير_سوبسكريبير": "pyventus.reactive.subscribers.subscriber.Subscriber",
    "بيفينتوس_ريكتيف_سوبسكريبيرس_سوبسكريبير_سوبسكريبير_التالي": "pyventus.reactive.subscribers.subscriber.Subscriber.next",
    "بيفينتوس_ريكتيف_سوبسكريبيرس_سوبسكريبير_سوبسكريبير_خطأ": "pyventus.reactive.subscribers.subscriber.Subscriber.error",
    "بيفينتوس_ريكتيف_سوبسكريبيرس_سوبسكريبير_سوبسكريبير_كومبليت": "pyventus.reactive.subscribers.subscriber.Subscriber.complete",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تاسك_وبسيرفابل_تاسك": "pyventus.reactive.observables.observable_task.ObservableTask",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تاسك_وبسيرفابل_تاسك_إلى_ثريد": "pyventus.reactive.observables.observable_task.ObservableTask.to_thread",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تاسك_وبسيرفابل_تاسك_انتظار_فور_تاسكس": "pyventus.reactive.observables.observable_task.ObservableTask.wait_for_tasks",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق": "pyventus.reactive.observables.observable_stream.ObservableStream",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق_التالي": "pyventus.reactive.observables.observable_stream.ObservableStream.next",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق_انتظار_فور_تاسكس": "pyventus.reactive.observables.observable_stream.ObservableStream.wait_for_tasks",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق_خطأ": "pyventus.reactive.observables.observable_stream.ObservableStream.error",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق_كومبليت": "pyventus.reactive.observables.observable_stream.ObservableStream.complete",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة": "pyventus.reactive.observables.observable_value.ObservableValue",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_امسح_قيمة": "pyventus.reactive.observables.observable_value.ObservableValue.clear_value",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_انتظار_فور_تاسكس": "pyventus.reactive.observables.observable_value.ObservableValue.wait_for_tasks",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_بريم_سوبسكريبيرس": "pyventus.reactive.observables.observable_value.ObservableValue.prime_subscribers",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_جلب_خطأ": "pyventus.reactive.observables.observable_value.ObservableValue.get_error",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_جلب_قيمة": "pyventus.reactive.observables.observable_value.ObservableValue.get_value",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_ضبط_قيمة": "pyventus.reactive.observables.observable_value.ObservableValue.set_value",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل": "pyventus.reactive.observables.observable.Observable",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_احذف_سوبسكريبير": "pyventus.reactive.observables.observable.Observable.remove_subscriber",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_احذف_كل": "pyventus.reactive.observables.observable.Observable.remove_all",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_جلب_سوبسكريبير_عدد": "pyventus.reactive.observables.observable.Observable.get_subscriber_count",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_جلب_سوبسكريبيرس": "pyventus.reactive.observables.observable.Observable.get_subscribers",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_جلب_فاليد_سوبسكريبير": "pyventus.reactive.observables.observable.Observable.get_valid_subscriber",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_سوبسكريب": "pyventus.reactive.observables.observable.Observable.subscribe",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_يحتوي_سوبسكريبير": "pyventus.reactive.observables.observable.Observable.contains_subscriber",
    "بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وتيلس_اس_وبسيرفابل_تاسك": "pyventus.reactive.observables.observable_utils.as_observable_task",
    "بيفينتوس_ريكتيف_وبسيرفيرس_وبسيرفير_وبسيرفير": "pyventus.reactive.observers.observer.Observer",
    "بيفينتوس_ريكتيف_وبسيرفيرس_وبسيرفير_وبسيرفير_التالي": "pyventus.reactive.observers.observer.Observer.next",
    "بيفينتوس_ريكتيف_وبسيرفيرس_وبسيرفير_وبسيرفير_خطأ": "pyventus.reactive.observers.observer.Observer.error",
    "بيفينتوس_ريكتيف_وبسيرفيرس_وبسيرفير_وبسيرفير_كومبليت": "pyventus.reactive.observers.observer.Observer.complete",
    "بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك": "pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService",
    "بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_انتظار_فور_تاسكس": "pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.wait_for_tasks",
    "بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_جوارد": "pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.guard",
    "بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_سوبميت": "pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.submit",
    "بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_كل_تاسكس": "pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.all_tasks",
    "بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_هل_لوب_رونينج": "pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.is_loop_running",
    "بيفينتوس_كور_بروسيسينج_بروسيسينج_سيرفيك_بروسيسينج_سيرفيك": "pyventus.core.processing.processing_service.ProcessingService",
    "بيفينتوس_كور_بروسيسينج_بروسيسينج_سيرفيك_بروسيسينج_سيرفيك_سوبميت": "pyventus.core.processing.processing_service.ProcessingService.submit",
    "بيفينتوس_كور_بروسيسينج_فاستابي_فاستابي_بروسيسينج_سيرفيك_فاست_API_بروسيسينج_سيرفيك": "pyventus.core.processing.fastapi.fastapi_processing_service.FastAPIProcessingService",
    "بيفينتوس_كور_بروسيسينج_فاستابي_فاستابي_بروسيسينج_سيرفيك_فاست_API_بروسيسينج_سيرفيك_سوبميت": "pyventus.core.processing.fastapi.fastapi_processing_service.FastAPIProcessingService.submit",
    "بيفينتوس_كور_بروسيسينج_يكسيكوتور_يكسيكوتور_بروسيسينج_سيرفيك_يكسيكوتور_بروسيسينج_سيرفيك": "pyventus.core.processing.executor.executor_processing_service.ExecutorProcessingService",
    "بيفينتوس_كور_بروسيسينج_يكسيكوتور_يكسيكوتور_بروسيسينج_سيرفيك_يكسيكوتور_بروسيسينج_سيرفيك_سوبميت": "pyventus.core.processing.executor.executor_processing_service.ExecutorProcessingService.submit",
    "بيفينتوس_كور_بروسيسينج_يكسيكوتور_يكسيكوتور_بروسيسينج_سيرفيك_يكسيكوتور_بروسيسينج_سيرفيك_شوتدون": "pyventus.core.processing.executor.executor_processing_service.ExecutorProcessingService.shutdown",
    "بيفينتوس_كور_سوبسكريبتيونس_سوبسكريبتيون_سوبسكريبتيون": "pyventus.core.subscriptions.subscription.Subscription",
    "بيفينتوس_كور_سوبسكريبتيونس_سوبسكريبتيون_سوبسكريبتيون_ونسوبسكريب": "pyventus.core.subscriptions.subscription.Subscription.unsubscribe",
    "بيفينتوس_كور_سوبسكريبتيونس_سوبسكريبتيون_كونتيكست_سوبسكريبتيون_كونتيكست": "pyventus.core.subscriptions.subscription_context.SubscriptionContext",
    "بيفينتوس_كور_سوبسكريبتيونس_سوبسكريبتيون_كونتيكست_سوبسكريبتيون_كونتيكست_ونباك": "pyventus.core.subscriptions.subscription_context.SubscriptionContext.unpack",
    "بيفينتوس_كور_سوبسكريبتيونس_ونسوبسكريبابل_ونسوبسكريبابل": "pyventus.core.subscriptions.unsubscribable.Unsubscribable",
    "بيفينتوس_كور_سوبسكريبتيونس_ونسوبسكريبابل_ونسوبسكريبابل_ونسوبسكريب": "pyventus.core.subscriptions.unsubscribable.Unsubscribable.unsubscribe",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت": "pyventus.core.collections.multi_bidict.MultiBidict",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_أدرج": "pyventus.core.collections.multi_bidict.MultiBidict.insert",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_إلى_قاموس": "pyventus.core.collections.multi_bidict.MultiBidict.to_dict",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_احذف": "pyventus.core.collections.multi_bidict.MultiBidict.remove",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_احذف_قيمة": "pyventus.core.collections.multi_bidict.MultiBidict.remove_value",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_احذف_مفتاح": "pyventus.core.collections.multi_bidict.MultiBidict.remove_key",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_ار_اسوسياتيد": "pyventus.core.collections.multi_bidict.MultiBidict.are_associated",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_اسحب_قيمة": "pyventus.core.collections.multi_bidict.MultiBidict.pop_value",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_اسحب_مفتاح": "pyventus.core.collections.multi_bidict.MultiBidict.pop_key",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_امسح": "pyventus.core.collections.multi_bidict.MultiBidict.clear",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_جلب_قيم_فروم_مفاتيح": "pyventus.core.collections.multi_bidict.MultiBidict.get_values_from_keys",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_جلب_قيمة_عدد_فروم_مفتاح": "pyventus.core.collections.multi_bidict.MultiBidict.get_value_count_from_key",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_جلب_مفاتيح_فروم_قيم": "pyventus.core.collections.multi_bidict.MultiBidict.get_keys_from_values",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_جلب_مفتاح_عدد_فروم_قيمة": "pyventus.core.collections.multi_bidict.MultiBidict.get_key_count_from_value",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_يحتوي_قيمة": "pyventus.core.collections.multi_bidict.MultiBidict.contains_value",
    "بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_يحتوي_مفتاح": "pyventus.core.collections.multi_bidict.MultiBidict.contains_key",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس": "pyventus.core.constants.stdout_colors.StdOutColors",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_BLUE_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.BLUE_TEXT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_BOLD_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.BOLD_TEXT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_CYAN_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.CYAN_TEXT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_GREEN_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.GREEN_TEXT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_RED_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.RED_TEXT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_افتراضي_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.DEFAULT_TEXT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_بوربل_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.PURPLE_TEXT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_ونديرلين_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.UNDERLINE_TEXT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_يلو_TEXT": "pyventus.core.constants.stdout_colors.StdOutColors.YELLOW_TEXT",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير": "pyventus.core.loggers.stdout_logger.StdOutLogger",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_إعداد": "pyventus.core.loggers.stdout_logger.StdOutLogger.config",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_بويلد_مسج": "pyventus.core.loggers.stdout_logger.StdOutLogger.build_msg",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_خطأ": "pyventus.core.loggers.stdout_logger.StdOutLogger.error",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_ديبوج": "pyventus.core.loggers.stdout_logger.StdOutLogger.debug",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_كريتيكال": "pyventus.core.loggers.stdout_logger.StdOutLogger.critical",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_معلومات": "pyventus.core.loggers.stdout_logger.StdOutLogger.info",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_وارنينج": "pyventus.core.loggers.stdout_logger.StdOutLogger.warning",
    "بيفينتوس_كور_لوجيرس_لوجير_لوجير": "pyventus.core.loggers.logger.Logger",
    "بيفينتوس_كور_لوجيرس_لوجير_لوجير_خطأ": "pyventus.core.loggers.logger.Logger.error",
    "بيفينتوس_كور_لوجيرس_لوجير_لوجير_ديبوج": "pyventus.core.loggers.logger.Logger.debug",
    "بيفينتوس_كور_لوجيرس_لوجير_لوجير_كريتيكال": "pyventus.core.loggers.logger.Logger.critical",
    "بيفينتوس_كور_لوجيرس_لوجير_لوجير_معلومات": "pyventus.core.loggers.logger.Logger.info",
    "بيفينتوس_كور_لوجيرس_لوجير_لوجير_وارنينج": "pyventus.core.loggers.logger.Logger.warning",
    "بيفينتوس_كور_وتيلس_ريبر_وتيلس_اتريبوتيس_ريبر": "pyventus.core.utils.repr_utils.attributes_repr",
    "بيفينتوس_كور_وتيلس_ريبر_وتيلس_سوماريزيد_ريبر": "pyventus.core.utils.repr_utils.summarized_repr",
    "بيفينتوس_كور_وتيلس_ريبر_وتيلس_فورماتيد_ريبر": "pyventus.core.utils.repr_utils.formatted_repr",
    "بيفينتوس_كور_وتيلس_ريبر_وتيلس_هيكس_يد_ريبر": "pyventus.core.utils.repr_utils.hex_id_repr",
    "بيفينتوس_كور_وتيلس_كالابل_وتيلس_جلب_كالابل_اسم": "pyventus.core.utils.callable_utils.get_callable_name",
    "بيفينتوس_كور_وتيلس_كالابل_وتيلس_فاليدات_كالابل": "pyventus.core.utils.callable_utils.validate_callable",
    "بيفينتوس_كور_وتيلس_كالابل_وتيلس_كالابل_غلاف": "pyventus.core.utils.callable_utils.CallableWrapper",
    "بيفينتوس_كور_وتيلس_كالابل_وتيلس_كالابل_غلاف_تدفق": "pyventus.core.utils.callable_utils.CallableWrapper.stream",
    "بيفينتوس_كور_وتيلس_كالابل_وتيلس_كالابل_غلاف_يكسيكوت": "pyventus.core.utils.callable_utils.CallableWrapper.execute",
    "بيفينتوس_كور_وتيلس_كالابل_وتيلس_هل_كالابل_اسينك": "pyventus.core.utils.callable_utils.is_callable_async",
    "بيفينتوس_كور_وتيلس_كالابل_وتيلس_هل_كالابل_جينيراتور": "pyventus.core.utils.callable_utils.is_callable_generator",
    "بيفينتوس_كور_يكسيبتيونس_بيفينتوس_استثناء_بيفينتوس_استثناء": "pyventus.core.exceptions.pyventus_exception.PyventusException",
    "بيفينتوس_كور_يكسيبتيونس_بيفينتوس_يمبورت_استثناء_بيفينتوس_يمبورت_استثناء": "pyventus.core.exceptions.pyventus_import_exception.PyventusImportException",
    "بيفينتوس_يفينتس_سوبسكريبيرس_يفينت_سوبسكريبير_يفينت_سوبسكريبير": "pyventus.events.subscribers.event_subscriber.EventSubscriber",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير": "pyventus.events.linkers.event_linker.EventLinker",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_احذف": "pyventus.events.linkers.event_linker.EventLinker.remove",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_احذف_سوبسكريبير": "pyventus.events.linkers.event_linker.EventLinker.remove_subscriber",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_احذف_كل": "pyventus.events.linkers.event_linker.EventLinker.remove_all",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_احذف_يفينت": "pyventus.events.linkers.event_linker.EventLinker.remove_event",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_ار_لينكيد": "pyventus.events.linkers.event_linker.EventLinker.are_linked",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_أقصى_سوبسكريبيرس": "pyventus.events.linkers.event_linker.EventLinker.get_max_subscribers",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_افتراضي_سوكسيس_رد_نداء": "pyventus.events.linkers.event_linker.EventLinker.get_default_success_callback",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_افتراضي_فيلور_رد_نداء": "pyventus.events.linkers.event_linker.EventLinker.get_default_failure_callback",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_ريجيستري": "pyventus.events.linkers.event_linker.EventLinker.get_registry",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_سوبسكريبير_عدد": "pyventus.events.linkers.event_linker.EventLinker.get_subscriber_count",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_سوبسكريبير_عدد_فروم_يفينت": "pyventus.events.linkers.event_linker.EventLinker.get_subscriber_count_from_event",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_سوبسكريبيرس": "pyventus.events.linkers.event_linker.EventLinker.get_subscribers",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_سوبسكريبيرس_فروم_يفينتس": "pyventus.events.linkers.event_linker.EventLinker.get_subscribers_from_events",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_فاليد_سوبسكريبير": "pyventus.events.linkers.event_linker.EventLinker.get_valid_subscriber",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_فاليد_يفينت_اسم": "pyventus.events.linkers.event_linker.EventLinker.get_valid_event_name",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_يفينت_عدد": "pyventus.events.linkers.event_linker.EventLinker.get_event_count",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_يفينت_عدد_فروم_سوبسكريبير": "pyventus.events.linkers.event_linker.EventLinker.get_event_count_from_subscriber",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_يفينتس": "pyventus.events.linkers.event_linker.EventLinker.get_events",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_يفينتس_فروم_سوبسكريبيرس": "pyventus.events.linkers.event_linker.EventLinker.get_events_from_subscribers",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_سوبسكريب": "pyventus.events.linkers.event_linker.EventLinker.subscribe",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_عند": "pyventus.events.linkers.event_linker.EventLinker.on",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_هل_يمبتي": "pyventus.events.linkers.event_linker.EventLinker.is_empty",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_ونك": "pyventus.events.linkers.event_linker.EventLinker.once",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_يحتوي_سوبسكريبير": "pyventus.events.linkers.event_linker.EventLinker.contains_subscriber",
    "بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_يحتوي_يفينت": "pyventus.events.linkers.event_linker.EventLinker.contains_event",
    "بيفينتوس_يفينتس_هاندليرس_يفينت_هاندلير_يفينت_هاندلير": "pyventus.events.handlers.event_handler.EventHandler",
    "بيفينتوس_يفينتس_هاندليرس_يفينت_هاندلير_يفينت_هاندلير_يكسيكوت": "pyventus.events.handlers.event_handler.EventHandler.execute",
    "بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_اسينك_IO_يفينت_يميتير": "pyventus.events.emitters.event_emitter_utils.AsyncIOEventEmitter",
    "بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_ريديس_يفينت_يميتير": "pyventus.events.emitters.event_emitter_utils.RedisEventEmitter",
    "بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_سيليري_يفينت_يميتير": "pyventus.events.emitters.event_emitter_utils.CeleryEventEmitter",
    "بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_فاست_API_يفينت_يميتير": "pyventus.events.emitters.event_emitter_utils.FastAPIEventEmitter",
    "بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_يكسيكوتور_يفينت_يميتير": "pyventus.events.emitters.event_emitter_utils.ExecutorEventEmitter",
    "بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_يكسيكوتور_يفينت_يميتير_كتكس": "pyventus.events.emitters.event_emitter_utils.ExecutorEventEmitterCtx",
    "بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_يفينت_يميتير": "pyventus.events.emitters.event_emitter.EventEmitter",
    "بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_يفينت_يميتير_يميت": "pyventus.events.emitters.event_emitter.EventEmitter.emit",
}

PYVENTUS_CONSTS = {
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_BLUE": "pyventus.core.constants.stdout_colors.StdOutColors.BLUE",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_BOLD": "pyventus.core.constants.stdout_colors.StdOutColors.BOLD",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_CYAN": "pyventus.core.constants.stdout_colors.StdOutColors.CYAN",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_GREEN": "pyventus.core.constants.stdout_colors.StdOutColors.GREEN",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_RED": "pyventus.core.constants.stdout_colors.StdOutColors.RED",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_افتراضي": "pyventus.core.constants.stdout_colors.StdOutColors.DEFAULT",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_بوربل": "pyventus.core.constants.stdout_colors.StdOutColors.PURPLE",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_ونديرلين": "pyventus.core.constants.stdout_colors.StdOutColors.UNDERLINE",
    "بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_يلو": "pyventus.core.constants.stdout_colors.StdOutColors.YELLOW",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_DEBUG": "pyventus.core.loggers.stdout_logger.DEBUG",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ERROR": "pyventus.core.loggers.stdout_logger.ERROR",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_INFO": "pyventus.core.loggers.stdout_logger.INFO",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_كريتيكال": "pyventus.core.loggers.stdout_logger.CRITICAL",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_نوتسيت": "pyventus.core.loggers.stdout_logger.NOTSET",
    "بيفينتوس_كور_لوجيرس_ستداوت_لوجير_وارنينج": "pyventus.core.loggers.stdout_logger.WARNING",
}

IMPORT_MODULES = ['pyventus', 'pyventus.core.collections.multi_bidict', 'pyventus.core.constants.stdout_colors', 'pyventus.core.exceptions.pyventus_exception', 'pyventus.core.exceptions.pyventus_import_exception', 'pyventus.core.loggers.logger', 'pyventus.core.loggers.stdout_logger', 'pyventus.core.processing.asyncio.asyncio_processing_service', 'pyventus.core.processing.executor.executor_processing_service', 'pyventus.core.processing.fastapi.fastapi_processing_service', 'pyventus.core.processing.processing_service', 'pyventus.core.subscriptions.subscription', 'pyventus.core.subscriptions.subscription_context', 'pyventus.core.subscriptions.unsubscribable', 'pyventus.core.utils.callable_utils', 'pyventus.core.utils.repr_utils', 'pyventus.events.emitters.event_emitter', 'pyventus.events.emitters.event_emitter_utils', 'pyventus.events.handlers.event_handler', 'pyventus.events.linkers.event_linker', 'pyventus.events.subscribers.event_subscriber', 'pyventus.reactive.observables.observable', 'pyventus.reactive.observables.observable_stream', 'pyventus.reactive.observables.observable_task', 'pyventus.reactive.observables.observable_utils', 'pyventus.reactive.observables.observable_value', 'pyventus.reactive.observers.observer', 'pyventus.reactive.subscribers.subscriber']
IMPORT_CHECK = r"(?<![\w.])(?:pyventus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVENTUS_HELP = [
    "# pyventus - مكتبة pyventus للغة APL",
]

_PYVENTUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyventus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVENTUS_CONSTS:
        return PYVENTUS_CONSTS[word]
    if word in PYVENTUS_FUNCS:
        return PYVENTUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVENTUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVENTUS_TOKEN.sub(_pyventus_replace, text)
