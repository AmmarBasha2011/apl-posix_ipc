"""مولّد تلقائياً — مكتبة posix_ipc لـ APL.

مكتبة posix_ipc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية posix_ipc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POSIX_IPC_FUNCS = {
    "بوسيكس_يبك_بوسي_خطأ": "posix_ipc.BusyError",
    "بوسيكس_يبك_بيرميسيونس_خطأ": "posix_ipc.PermissionsError",
    "بوسيكس_يبك_خطأ": "posix_ipc.Error",
    "بوسيكس_يبك_سيجنال_خطأ": "posix_ipc.SignalError",
    "بوسيكس_يبك_سيمافور": "posix_ipc.Semaphore",
    "بوسيكس_يبك_سيمافور_أغلق": "posix_ipc.Semaphore.close",
    "بوسيكس_يبك_سيمافور_اكوير": "posix_ipc.Semaphore.acquire",
    "بوسيكس_يبك_سيمافور_ريليس": "posix_ipc.Semaphore.release",
    "بوسيكس_يبك_سيمافور_ونلينك": "posix_ipc.Semaphore.unlink",
    "بوسيكس_يبك_شاريد_ميموري": "posix_ipc.SharedMemory",
    "بوسيكس_يبك_شاريد_ميموري_أغلق_فد": "posix_ipc.SharedMemory.close_fd",
    "بوسيكس_يبك_شاريد_ميموري_فيلينو": "posix_ipc.SharedMemory.fileno",
    "بوسيكس_يبك_شاريد_ميموري_ونلينك": "posix_ipc.SharedMemory.unlink",
    "بوسيكس_يبك_ميساج_كويوي": "posix_ipc.MessageQueue",
    "بوسيكس_يبك_ميساج_كويوي_أغلق": "posix_ipc.MessageQueue.close",
    "بوسيكس_يبك_ميساج_كويوي_ريسيف": "posix_ipc.MessageQueue.receive",
    "بوسيكس_يبك_ميساج_كويوي_ريكويست_نوتيفيكاتيون": "posix_ipc.MessageQueue.request_notification",
    "بوسيكس_يبك_ميساج_كويوي_سيند": "posix_ipc.MessageQueue.send",
    "بوسيكس_يبك_ميساج_كويوي_فيلينو": "posix_ipc.MessageQueue.fileno",
    "بوسيكس_يبك_ميساج_كويوي_ونلينك": "posix_ipc.MessageQueue.unlink",
    "بوسيكس_يبك_ونلينك_سيمافور": "posix_ipc.unlink_semaphore",
    "بوسيكس_يبك_ونلينك_شاريد_ميموري": "posix_ipc.unlink_shared_memory",
    "بوسيكس_يبك_ونلينك_ميساج_كويوي": "posix_ipc.unlink_message_queue",
    "بوسيكس_يبك_يكسيستينتيال_خطأ": "posix_ipc.ExistentialError",
}

POSIX_IPC_CONSTS = {
    "بوسيكس_يبك_O_CREAT": "posix_ipc.O_CREAT",
    "بوسيكس_يبك_O_CREX": "posix_ipc.O_CREX",
    "بوسيكس_يبك_O_EXCL": "posix_ipc.O_EXCL",
    "بوسيكس_يبك_O_RDWR": "posix_ipc.O_RDWR",
    "بوسيكس_يبك_O_TRUNC": "posix_ipc.O_TRUNC",
    "بوسيكس_يبك_O_ردونلي": "posix_ipc.O_RDONLY",
    "بوسيكس_يبك_O_نونبلوك": "posix_ipc.O_NONBLOCK",
    "بوسيكس_يبك_O_ورونلي": "posix_ipc.O_WRONLY",
    "بوسيكس_يبك_PAGE_SIZE": "posix_ipc.PAGE_SIZE",
    "بوسيكس_يبك_QUEUE_بريوريتي_MAX": "posix_ipc.QUEUE_PRIORITY_MAX",
    "بوسيكس_يبك_QUEUE_ميساج_SIZE_MAX_افتراضي": "posix_ipc.QUEUE_MESSAGE_SIZE_MAX_DEFAULT",
    "بوسيكس_يبك_QUEUE_ميساجيس_MAX_افتراضي": "posix_ipc.QUEUE_MESSAGES_MAX_DEFAULT",
    "بوسيكس_يبك_USER_سيجنال_MAX": "posix_ipc.USER_SIGNAL_MAX",
    "بوسيكس_يبك_USER_سيجنال_MIN": "posix_ipc.USER_SIGNAL_MIN",
    "بوسيكس_يبك_سيمافور_VALUE_MAX": "posix_ipc.SEMAPHORE_VALUE_MAX",
    "بوسيكس_يبك_سيمافور_VALUE_سوبورتيد": "posix_ipc.SEMAPHORE_VALUE_SUPPORTED",
    "بوسيكس_يبك_سيمافور_مهلة_سوبورتيد": "posix_ipc.SEMAPHORE_TIMEOUT_SUPPORTED",
    "بوسيكس_يبك_فيرسيون": "posix_ipc.VERSION",
    "بوسيكس_يبك_ميساج_كويويس_سوبورتيد": "posix_ipc.MESSAGE_QUEUES_SUPPORTED",
}

IMPORT_MODULES = ['posix_ipc']
IMPORT_CHECK = r"(?<![\w.])(?:posix_ipc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POSIX_IPC_HELP = [
    "# posix_ipc - مكتبة posix_ipc للغة APL",
]

_POSIX_IPC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _posix_ipc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POSIX_IPC_CONSTS:
        return POSIX_IPC_CONSTS[word]
    if word in POSIX_IPC_FUNCS:
        return POSIX_IPC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POSIX_IPC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POSIX_IPC_TOKEN.sub(_posix_ipc_replace, text)
