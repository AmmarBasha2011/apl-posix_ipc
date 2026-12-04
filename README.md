# مكتبة posix_ipc للغة APL

مكتبة posix_ipc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `posix_ipc`.

## التثبيت

```
عمار مكتبة تحميل posix_ipc
```

أو من داخل مشروعك:

```apl
استورد posix_ipc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `posix_ipc`، فلازم تكون متسطبة:

```
pip install posix_ipc
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 24، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوسيكس_يبك_بوسي_خطأ` | `posix_ipc.BusyError` | دالة |
| `بوسيكس_يبك_بيرميسيونس_خطأ` | `posix_ipc.PermissionsError` | دالة |
| `بوسيكس_يبك_خطأ` | `posix_ipc.Error` | دالة |
| `بوسيكس_يبك_سيجنال_خطأ` | `posix_ipc.SignalError` | دالة |
| `بوسيكس_يبك_سيمافور` | `posix_ipc.Semaphore` | دالة |
| `بوسيكس_يبك_سيمافور_أغلق` | `posix_ipc.Semaphore.close` | دالة |
| `بوسيكس_يبك_سيمافور_اكوير` | `posix_ipc.Semaphore.acquire` | دالة |
| `بوسيكس_يبك_سيمافور_ريليس` | `posix_ipc.Semaphore.release` | دالة |
| `بوسيكس_يبك_سيمافور_ونلينك` | `posix_ipc.Semaphore.unlink` | دالة |
| `بوسيكس_يبك_شاريد_ميموري` | `posix_ipc.SharedMemory` | دالة |
| `بوسيكس_يبك_شاريد_ميموري_أغلق_فد` | `posix_ipc.SharedMemory.close_fd` | دالة |
| `بوسيكس_يبك_شاريد_ميموري_فيلينو` | `posix_ipc.SharedMemory.fileno` | دالة |
| `بوسيكس_يبك_شاريد_ميموري_ونلينك` | `posix_ipc.SharedMemory.unlink` | دالة |
| `بوسيكس_يبك_ميساج_كويوي` | `posix_ipc.MessageQueue` | دالة |
| `بوسيكس_يبك_ميساج_كويوي_أغلق` | `posix_ipc.MessageQueue.close` | دالة |
| `بوسيكس_يبك_ميساج_كويوي_ريسيف` | `posix_ipc.MessageQueue.receive` | دالة |
| `بوسيكس_يبك_ميساج_كويوي_ريكويست_نوتيفيكاتيون` | `posix_ipc.MessageQueue.request_notification` | دالة |
| `بوسيكس_يبك_ميساج_كويوي_سيند` | `posix_ipc.MessageQueue.send` | دالة |
| `بوسيكس_يبك_ميساج_كويوي_فيلينو` | `posix_ipc.MessageQueue.fileno` | دالة |
| `بوسيكس_يبك_ميساج_كويوي_ونلينك` | `posix_ipc.MessageQueue.unlink` | دالة |
| `بوسيكس_يبك_ونلينك_سيمافور` | `posix_ipc.unlink_semaphore` | دالة |
| `بوسيكس_يبك_ونلينك_شاريد_ميموري` | `posix_ipc.unlink_shared_memory` | دالة |
| `بوسيكس_يبك_ونلينك_ميساج_كويوي` | `posix_ipc.unlink_message_queue` | دالة |
| `بوسيكس_يبك_يكسيستينتيال_خطأ` | `posix_ipc.ExistentialError` | دالة |
| `بوسيكس_يبك_O_CREAT` | `posix_ipc.O_CREAT` | ثابت |
| `بوسيكس_يبك_O_CREX` | `posix_ipc.O_CREX` | ثابت |
| `بوسيكس_يبك_O_EXCL` | `posix_ipc.O_EXCL` | ثابت |
| `بوسيكس_يبك_O_RDWR` | `posix_ipc.O_RDWR` | ثابت |
| `بوسيكس_يبك_O_TRUNC` | `posix_ipc.O_TRUNC` | ثابت |
| `بوسيكس_يبك_O_ردونلي` | `posix_ipc.O_RDONLY` | ثابت |
| `بوسيكس_يبك_O_نونبلوك` | `posix_ipc.O_NONBLOCK` | ثابت |
| `بوسيكس_يبك_O_ورونلي` | `posix_ipc.O_WRONLY` | ثابت |
| `بوسيكس_يبك_PAGE_SIZE` | `posix_ipc.PAGE_SIZE` | ثابت |
| `بوسيكس_يبك_QUEUE_بريوريتي_MAX` | `posix_ipc.QUEUE_PRIORITY_MAX` | ثابت |
| `بوسيكس_يبك_QUEUE_ميساج_SIZE_MAX_افتراضي` | `posix_ipc.QUEUE_MESSAGE_SIZE_MAX_DEFAULT` | ثابت |
| `بوسيكس_يبك_QUEUE_ميساجيس_MAX_افتراضي` | `posix_ipc.QUEUE_MESSAGES_MAX_DEFAULT` | ثابت |
| `بوسيكس_يبك_USER_سيجنال_MAX` | `posix_ipc.USER_SIGNAL_MAX` | ثابت |
| `بوسيكس_يبك_USER_سيجنال_MIN` | `posix_ipc.USER_SIGNAL_MIN` | ثابت |
| `بوسيكس_يبك_سيمافور_VALUE_MAX` | `posix_ipc.SEMAPHORE_VALUE_MAX` | ثابت |
| `بوسيكس_يبك_سيمافور_VALUE_سوبورتيد` | `posix_ipc.SEMAPHORE_VALUE_SUPPORTED` | ثابت |
| `بوسيكس_يبك_سيمافور_مهلة_سوبورتيد` | `posix_ipc.SEMAPHORE_TIMEOUT_SUPPORTED` | ثابت |
| `بوسيكس_يبك_فيرسيون` | `posix_ipc.VERSION` | ثابت |
| `بوسيكس_يبك_ميساج_كويويس_سوبورتيد` | `posix_ipc.MESSAGE_QUEUES_SUPPORTED` | ثابت |
