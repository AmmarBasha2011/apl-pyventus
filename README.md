Last updated: 2026-12-07

# مكتبة pyventus للغة APL

مكتبة pyventus للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyventus`.

## التثبيت

```
عمار مكتبة تحميل pyventus
```

أو من داخل مشروعك:

```apl
استورد pyventus
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyventus`، فلازم تكون متسطبة:

```
pip install pyventus
```

## الكلمات اللي بتضيفها

**156 عنصراً عربياً** (الدوال: 141، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفينتوس_ريكتيف_سوبسكريبيرس_سوبسكريبير_سوبسكريبير` | `pyventus.reactive.subscribers.subscriber.Subscriber` | دالة |
| `بيفينتوس_ريكتيف_سوبسكريبيرس_سوبسكريبير_سوبسكريبير_التالي` | `pyventus.reactive.subscribers.subscriber.Subscriber.next` | دالة |
| `بيفينتوس_ريكتيف_سوبسكريبيرس_سوبسكريبير_سوبسكريبير_خطأ` | `pyventus.reactive.subscribers.subscriber.Subscriber.error` | دالة |
| `بيفينتوس_ريكتيف_سوبسكريبيرس_سوبسكريبير_سوبسكريبير_كومبليت` | `pyventus.reactive.subscribers.subscriber.Subscriber.complete` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تاسك_وبسيرفابل_تاسك` | `pyventus.reactive.observables.observable_task.ObservableTask` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تاسك_وبسيرفابل_تاسك_إلى_ثريد` | `pyventus.reactive.observables.observable_task.ObservableTask.to_thread` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تاسك_وبسيرفابل_تاسك_انتظار_فور_تاسكس` | `pyventus.reactive.observables.observable_task.ObservableTask.wait_for_tasks` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق` | `pyventus.reactive.observables.observable_stream.ObservableStream` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق_التالي` | `pyventus.reactive.observables.observable_stream.ObservableStream.next` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق_انتظار_فور_تاسكس` | `pyventus.reactive.observables.observable_stream.ObservableStream.wait_for_tasks` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق_خطأ` | `pyventus.reactive.observables.observable_stream.ObservableStream.error` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_تدفق_وبسيرفابل_تدفق_كومبليت` | `pyventus.reactive.observables.observable_stream.ObservableStream.complete` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة` | `pyventus.reactive.observables.observable_value.ObservableValue` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_امسح_قيمة` | `pyventus.reactive.observables.observable_value.ObservableValue.clear_value` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_انتظار_فور_تاسكس` | `pyventus.reactive.observables.observable_value.ObservableValue.wait_for_tasks` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_بريم_سوبسكريبيرس` | `pyventus.reactive.observables.observable_value.ObservableValue.prime_subscribers` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_جلب_خطأ` | `pyventus.reactive.observables.observable_value.ObservableValue.get_error` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_جلب_قيمة` | `pyventus.reactive.observables.observable_value.ObservableValue.get_value` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_قيمة_وبسيرفابل_قيمة_ضبط_قيمة` | `pyventus.reactive.observables.observable_value.ObservableValue.set_value` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل` | `pyventus.reactive.observables.observable.Observable` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_احذف_سوبسكريبير` | `pyventus.reactive.observables.observable.Observable.remove_subscriber` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_احذف_كل` | `pyventus.reactive.observables.observable.Observable.remove_all` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_جلب_سوبسكريبير_عدد` | `pyventus.reactive.observables.observable.Observable.get_subscriber_count` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_جلب_سوبسكريبيرس` | `pyventus.reactive.observables.observable.Observable.get_subscribers` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_جلب_فاليد_سوبسكريبير` | `pyventus.reactive.observables.observable.Observable.get_valid_subscriber` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_سوبسكريب` | `pyventus.reactive.observables.observable.Observable.subscribe` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وبسيرفابل_يحتوي_سوبسكريبير` | `pyventus.reactive.observables.observable.Observable.contains_subscriber` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفابليس_وبسيرفابل_وتيلس_اس_وبسيرفابل_تاسك` | `pyventus.reactive.observables.observable_utils.as_observable_task` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفيرس_وبسيرفير_وبسيرفير` | `pyventus.reactive.observers.observer.Observer` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفيرس_وبسيرفير_وبسيرفير_التالي` | `pyventus.reactive.observers.observer.Observer.next` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفيرس_وبسيرفير_وبسيرفير_خطأ` | `pyventus.reactive.observers.observer.Observer.error` | دالة |
| `بيفينتوس_ريكتيف_وبسيرفيرس_وبسيرفير_وبسيرفير_كومبليت` | `pyventus.reactive.observers.observer.Observer.complete` | دالة |
| `بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك` | `pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService` | دالة |
| `بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_انتظار_فور_تاسكس` | `pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.wait_for_tasks` | دالة |
| `بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_جوارد` | `pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.guard` | دالة |
| `بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_سوبميت` | `pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.submit` | دالة |
| `بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_كل_تاسكس` | `pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.all_tasks` | دالة |
| `بيفينتوس_كور_بروسيسينج_اسينسيو_اسينسيو_بروسيسينج_سيرفيك_اسينك_IO_بروسيسينج_سيرفيك_هل_لوب_رونينج` | `pyventus.core.processing.asyncio.asyncio_processing_service.AsyncIOProcessingService.is_loop_running` | دالة |
| `بيفينتوس_كور_بروسيسينج_بروسيسينج_سيرفيك_بروسيسينج_سيرفيك` | `pyventus.core.processing.processing_service.ProcessingService` | دالة |
| `بيفينتوس_كور_بروسيسينج_بروسيسينج_سيرفيك_بروسيسينج_سيرفيك_سوبميت` | `pyventus.core.processing.processing_service.ProcessingService.submit` | دالة |
| `بيفينتوس_كور_بروسيسينج_فاستابي_فاستابي_بروسيسينج_سيرفيك_فاست_API_بروسيسينج_سيرفيك` | `pyventus.core.processing.fastapi.fastapi_processing_service.FastAPIProcessingService` | دالة |
| `بيفينتوس_كور_بروسيسينج_فاستابي_فاستابي_بروسيسينج_سيرفيك_فاست_API_بروسيسينج_سيرفيك_سوبميت` | `pyventus.core.processing.fastapi.fastapi_processing_service.FastAPIProcessingService.submit` | دالة |
| `بيفينتوس_كور_بروسيسينج_يكسيكوتور_يكسيكوتور_بروسيسينج_سيرفيك_يكسيكوتور_بروسيسينج_سيرفيك` | `pyventus.core.processing.executor.executor_processing_service.ExecutorProcessingService` | دالة |
| `بيفينتوس_كور_بروسيسينج_يكسيكوتور_يكسيكوتور_بروسيسينج_سيرفيك_يكسيكوتور_بروسيسينج_سيرفيك_سوبميت` | `pyventus.core.processing.executor.executor_processing_service.ExecutorProcessingService.submit` | دالة |
| `بيفينتوس_كور_بروسيسينج_يكسيكوتور_يكسيكوتور_بروسيسينج_سيرفيك_يكسيكوتور_بروسيسينج_سيرفيك_شوتدون` | `pyventus.core.processing.executor.executor_processing_service.ExecutorProcessingService.shutdown` | دالة |
| `بيفينتوس_كور_سوبسكريبتيونس_سوبسكريبتيون_سوبسكريبتيون` | `pyventus.core.subscriptions.subscription.Subscription` | دالة |
| `بيفينتوس_كور_سوبسكريبتيونس_سوبسكريبتيون_سوبسكريبتيون_ونسوبسكريب` | `pyventus.core.subscriptions.subscription.Subscription.unsubscribe` | دالة |
| `بيفينتوس_كور_سوبسكريبتيونس_سوبسكريبتيون_كونتيكست_سوبسكريبتيون_كونتيكست` | `pyventus.core.subscriptions.subscription_context.SubscriptionContext` | دالة |
| `بيفينتوس_كور_سوبسكريبتيونس_سوبسكريبتيون_كونتيكست_سوبسكريبتيون_كونتيكست_ونباك` | `pyventus.core.subscriptions.subscription_context.SubscriptionContext.unpack` | دالة |
| `بيفينتوس_كور_سوبسكريبتيونس_ونسوبسكريبابل_ونسوبسكريبابل` | `pyventus.core.subscriptions.unsubscribable.Unsubscribable` | دالة |
| `بيفينتوس_كور_سوبسكريبتيونس_ونسوبسكريبابل_ونسوبسكريبابل_ونسوبسكريب` | `pyventus.core.subscriptions.unsubscribable.Unsubscribable.unsubscribe` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت` | `pyventus.core.collections.multi_bidict.MultiBidict` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_أدرج` | `pyventus.core.collections.multi_bidict.MultiBidict.insert` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_إلى_قاموس` | `pyventus.core.collections.multi_bidict.MultiBidict.to_dict` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_احذف` | `pyventus.core.collections.multi_bidict.MultiBidict.remove` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_احذف_قيمة` | `pyventus.core.collections.multi_bidict.MultiBidict.remove_value` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_احذف_مفتاح` | `pyventus.core.collections.multi_bidict.MultiBidict.remove_key` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_ار_اسوسياتيد` | `pyventus.core.collections.multi_bidict.MultiBidict.are_associated` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_اسحب_قيمة` | `pyventus.core.collections.multi_bidict.MultiBidict.pop_value` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_اسحب_مفتاح` | `pyventus.core.collections.multi_bidict.MultiBidict.pop_key` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_امسح` | `pyventus.core.collections.multi_bidict.MultiBidict.clear` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_جلب_قيم_فروم_مفاتيح` | `pyventus.core.collections.multi_bidict.MultiBidict.get_values_from_keys` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_جلب_قيمة_عدد_فروم_مفتاح` | `pyventus.core.collections.multi_bidict.MultiBidict.get_value_count_from_key` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_جلب_مفاتيح_فروم_قيم` | `pyventus.core.collections.multi_bidict.MultiBidict.get_keys_from_values` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_جلب_مفتاح_عدد_فروم_قيمة` | `pyventus.core.collections.multi_bidict.MultiBidict.get_key_count_from_value` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_يحتوي_قيمة` | `pyventus.core.collections.multi_bidict.MultiBidict.contains_value` | دالة |
| `بيفينتوس_كور_كوليكتيونس_مولتي_بيديكت_مولتي_بيديكت_يحتوي_مفتاح` | `pyventus.core.collections.multi_bidict.MultiBidict.contains_key` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس` | `pyventus.core.constants.stdout_colors.StdOutColors` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_BLUE_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.BLUE_TEXT` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_BOLD_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.BOLD_TEXT` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_CYAN_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.CYAN_TEXT` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_GREEN_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.GREEN_TEXT` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_RED_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.RED_TEXT` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_افتراضي_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.DEFAULT_TEXT` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_بوربل_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.PURPLE_TEXT` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_ونديرلين_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.UNDERLINE_TEXT` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_يلو_TEXT` | `pyventus.core.constants.stdout_colors.StdOutColors.YELLOW_TEXT` | دالة |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير` | `pyventus.core.loggers.stdout_logger.StdOutLogger` | دالة |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_إعداد` | `pyventus.core.loggers.stdout_logger.StdOutLogger.config` | دالة |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_بويلد_مسج` | `pyventus.core.loggers.stdout_logger.StdOutLogger.build_msg` | دالة |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_خطأ` | `pyventus.core.loggers.stdout_logger.StdOutLogger.error` | دالة |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_ديبوج` | `pyventus.core.loggers.stdout_logger.StdOutLogger.debug` | دالة |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_كريتيكال` | `pyventus.core.loggers.stdout_logger.StdOutLogger.critical` | دالة |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_معلومات` | `pyventus.core.loggers.stdout_logger.StdOutLogger.info` | دالة |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ستد_اوت_لوجير_وارنينج` | `pyventus.core.loggers.stdout_logger.StdOutLogger.warning` | دالة |
| `بيفينتوس_كور_لوجيرس_لوجير_لوجير` | `pyventus.core.loggers.logger.Logger` | دالة |
| `بيفينتوس_كور_لوجيرس_لوجير_لوجير_خطأ` | `pyventus.core.loggers.logger.Logger.error` | دالة |
| `بيفينتوس_كور_لوجيرس_لوجير_لوجير_ديبوج` | `pyventus.core.loggers.logger.Logger.debug` | دالة |
| `بيفينتوس_كور_لوجيرس_لوجير_لوجير_كريتيكال` | `pyventus.core.loggers.logger.Logger.critical` | دالة |
| `بيفينتوس_كور_لوجيرس_لوجير_لوجير_معلومات` | `pyventus.core.loggers.logger.Logger.info` | دالة |
| `بيفينتوس_كور_لوجيرس_لوجير_لوجير_وارنينج` | `pyventus.core.loggers.logger.Logger.warning` | دالة |
| `بيفينتوس_كور_وتيلس_ريبر_وتيلس_اتريبوتيس_ريبر` | `pyventus.core.utils.repr_utils.attributes_repr` | دالة |
| `بيفينتوس_كور_وتيلس_ريبر_وتيلس_سوماريزيد_ريبر` | `pyventus.core.utils.repr_utils.summarized_repr` | دالة |
| `بيفينتوس_كور_وتيلس_ريبر_وتيلس_فورماتيد_ريبر` | `pyventus.core.utils.repr_utils.formatted_repr` | دالة |
| `بيفينتوس_كور_وتيلس_ريبر_وتيلس_هيكس_يد_ريبر` | `pyventus.core.utils.repr_utils.hex_id_repr` | دالة |
| `بيفينتوس_كور_وتيلس_كالابل_وتيلس_جلب_كالابل_اسم` | `pyventus.core.utils.callable_utils.get_callable_name` | دالة |
| `بيفينتوس_كور_وتيلس_كالابل_وتيلس_فاليدات_كالابل` | `pyventus.core.utils.callable_utils.validate_callable` | دالة |
| `بيفينتوس_كور_وتيلس_كالابل_وتيلس_كالابل_غلاف` | `pyventus.core.utils.callable_utils.CallableWrapper` | دالة |
| `بيفينتوس_كور_وتيلس_كالابل_وتيلس_كالابل_غلاف_تدفق` | `pyventus.core.utils.callable_utils.CallableWrapper.stream` | دالة |
| `بيفينتوس_كور_وتيلس_كالابل_وتيلس_كالابل_غلاف_يكسيكوت` | `pyventus.core.utils.callable_utils.CallableWrapper.execute` | دالة |
| `بيفينتوس_كور_وتيلس_كالابل_وتيلس_هل_كالابل_اسينك` | `pyventus.core.utils.callable_utils.is_callable_async` | دالة |
| `بيفينتوس_كور_وتيلس_كالابل_وتيلس_هل_كالابل_جينيراتور` | `pyventus.core.utils.callable_utils.is_callable_generator` | دالة |
| `بيفينتوس_كور_يكسيبتيونس_بيفينتوس_استثناء_بيفينتوس_استثناء` | `pyventus.core.exceptions.pyventus_exception.PyventusException` | دالة |
| `بيفينتوس_كور_يكسيبتيونس_بيفينتوس_يمبورت_استثناء_بيفينتوس_يمبورت_استثناء` | `pyventus.core.exceptions.pyventus_import_exception.PyventusImportException` | دالة |
| `بيفينتوس_يفينتس_سوبسكريبيرس_يفينت_سوبسكريبير_يفينت_سوبسكريبير` | `pyventus.events.subscribers.event_subscriber.EventSubscriber` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير` | `pyventus.events.linkers.event_linker.EventLinker` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_احذف` | `pyventus.events.linkers.event_linker.EventLinker.remove` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_احذف_سوبسكريبير` | `pyventus.events.linkers.event_linker.EventLinker.remove_subscriber` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_احذف_كل` | `pyventus.events.linkers.event_linker.EventLinker.remove_all` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_احذف_يفينت` | `pyventus.events.linkers.event_linker.EventLinker.remove_event` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_ار_لينكيد` | `pyventus.events.linkers.event_linker.EventLinker.are_linked` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_أقصى_سوبسكريبيرس` | `pyventus.events.linkers.event_linker.EventLinker.get_max_subscribers` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_افتراضي_سوكسيس_رد_نداء` | `pyventus.events.linkers.event_linker.EventLinker.get_default_success_callback` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_افتراضي_فيلور_رد_نداء` | `pyventus.events.linkers.event_linker.EventLinker.get_default_failure_callback` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_ريجيستري` | `pyventus.events.linkers.event_linker.EventLinker.get_registry` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_سوبسكريبير_عدد` | `pyventus.events.linkers.event_linker.EventLinker.get_subscriber_count` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_سوبسكريبير_عدد_فروم_يفينت` | `pyventus.events.linkers.event_linker.EventLinker.get_subscriber_count_from_event` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_سوبسكريبيرس` | `pyventus.events.linkers.event_linker.EventLinker.get_subscribers` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_سوبسكريبيرس_فروم_يفينتس` | `pyventus.events.linkers.event_linker.EventLinker.get_subscribers_from_events` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_فاليد_سوبسكريبير` | `pyventus.events.linkers.event_linker.EventLinker.get_valid_subscriber` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_فاليد_يفينت_اسم` | `pyventus.events.linkers.event_linker.EventLinker.get_valid_event_name` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_يفينت_عدد` | `pyventus.events.linkers.event_linker.EventLinker.get_event_count` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_يفينت_عدد_فروم_سوبسكريبير` | `pyventus.events.linkers.event_linker.EventLinker.get_event_count_from_subscriber` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_يفينتس` | `pyventus.events.linkers.event_linker.EventLinker.get_events` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_جلب_يفينتس_فروم_سوبسكريبيرس` | `pyventus.events.linkers.event_linker.EventLinker.get_events_from_subscribers` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_سوبسكريب` | `pyventus.events.linkers.event_linker.EventLinker.subscribe` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_عند` | `pyventus.events.linkers.event_linker.EventLinker.on` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_هل_يمبتي` | `pyventus.events.linkers.event_linker.EventLinker.is_empty` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_ونك` | `pyventus.events.linkers.event_linker.EventLinker.once` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_يحتوي_سوبسكريبير` | `pyventus.events.linkers.event_linker.EventLinker.contains_subscriber` | دالة |
| `بيفينتوس_يفينتس_لينكيرس_يفينت_لينكير_يفينت_لينكير_يحتوي_يفينت` | `pyventus.events.linkers.event_linker.EventLinker.contains_event` | دالة |
| `بيفينتوس_يفينتس_هاندليرس_يفينت_هاندلير_يفينت_هاندلير` | `pyventus.events.handlers.event_handler.EventHandler` | دالة |
| `بيفينتوس_يفينتس_هاندليرس_يفينت_هاندلير_يفينت_هاندلير_يكسيكوت` | `pyventus.events.handlers.event_handler.EventHandler.execute` | دالة |
| `بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_اسينك_IO_يفينت_يميتير` | `pyventus.events.emitters.event_emitter_utils.AsyncIOEventEmitter` | دالة |
| `بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_ريديس_يفينت_يميتير` | `pyventus.events.emitters.event_emitter_utils.RedisEventEmitter` | دالة |
| `بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_سيليري_يفينت_يميتير` | `pyventus.events.emitters.event_emitter_utils.CeleryEventEmitter` | دالة |
| `بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_فاست_API_يفينت_يميتير` | `pyventus.events.emitters.event_emitter_utils.FastAPIEventEmitter` | دالة |
| `بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_يكسيكوتور_يفينت_يميتير` | `pyventus.events.emitters.event_emitter_utils.ExecutorEventEmitter` | دالة |
| `بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_وتيلس_يكسيكوتور_يفينت_يميتير_كتكس` | `pyventus.events.emitters.event_emitter_utils.ExecutorEventEmitterCtx` | دالة |
| `بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_يفينت_يميتير` | `pyventus.events.emitters.event_emitter.EventEmitter` | دالة |
| `بيفينتوس_يفينتس_يميتيرس_يفينت_يميتير_يفينت_يميتير_يميت` | `pyventus.events.emitters.event_emitter.EventEmitter.emit` | دالة |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_BLUE` | `pyventus.core.constants.stdout_colors.StdOutColors.BLUE` | ثابت |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_BOLD` | `pyventus.core.constants.stdout_colors.StdOutColors.BOLD` | ثابت |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_CYAN` | `pyventus.core.constants.stdout_colors.StdOutColors.CYAN` | ثابت |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_GREEN` | `pyventus.core.constants.stdout_colors.StdOutColors.GREEN` | ثابت |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_RED` | `pyventus.core.constants.stdout_colors.StdOutColors.RED` | ثابت |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_افتراضي` | `pyventus.core.constants.stdout_colors.StdOutColors.DEFAULT` | ثابت |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_بوربل` | `pyventus.core.constants.stdout_colors.StdOutColors.PURPLE` | ثابت |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_ونديرلين` | `pyventus.core.constants.stdout_colors.StdOutColors.UNDERLINE` | ثابت |
| `بيفينتوس_كور_كونستانتس_ستداوت_كولورس_ستد_اوت_كولورس_يلو` | `pyventus.core.constants.stdout_colors.StdOutColors.YELLOW` | ثابت |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_DEBUG` | `pyventus.core.loggers.stdout_logger.DEBUG` | ثابت |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_ERROR` | `pyventus.core.loggers.stdout_logger.ERROR` | ثابت |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_INFO` | `pyventus.core.loggers.stdout_logger.INFO` | ثابت |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_كريتيكال` | `pyventus.core.loggers.stdout_logger.CRITICAL` | ثابت |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_نوتسيت` | `pyventus.core.loggers.stdout_logger.NOTSET` | ثابت |
| `بيفينتوس_كور_لوجيرس_ستداوت_لوجير_وارنينج` | `pyventus.core.loggers.stdout_logger.WARNING` | ثابت |
