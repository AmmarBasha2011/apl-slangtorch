"""مولّد تلقائياً — مكتبة slangtorch لـ APL.

مكتبة slangtorch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slangtorch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLANGTORCH_FUNCS = {
    "سلانجتورتش_سلانجتورتش_أضف_لوديد_ديريكتوري_ينتري": "slangtorch.slangtorch.addLoadedDirectoryEntry",
    "سلانجتورتش_سلانجتورتش_امسح_بيرسيستينت_شادير_ذاكرة_مؤقتة": "slangtorch.slangtorch.clearPersistentShaderCache",
    "سلانجتورتش_سلانجتورتش_امسح_سيسيون_شادير_ذاكرة_مؤقتة": "slangtorch.slangtorch.clearSessionShaderCache",
    "سلانجتورتش_سلانجتورتش_امسح_شادير_كاتشيس": "slangtorch.slangtorch.clearShaderCaches",
    "سلانجتورتش_سلانجتورتش_بارس_ديبفيل": "slangtorch.slangtorch.parseDepfile",
    "سلانجتورتش_سلانجتورتش_تري_جلب_سلانج_ديناميك_ليبراري_مسار": "slangtorch.slangtorch.tryGetSlangDynamicLibraryPath",
    "سلانجتورتش_سلانجتورتش_جد_كل": "slangtorch.slangtorch.find_cl",
    "سلانجتورتش_سلانجتورتش_جلب_بي_مودول_يكستينسيون": "slangtorch.slangtorch.getPyModuleExtension",
    "سلانجتورتش_سلانجتورتش_جلب_فريد_سيسيون_فيرسيون": "slangtorch.slangtorch.getUniqueSessionVersion",
    "سلانجتورتش_سلانجتورتش_جلب_كورينت_سيسيون_فيرسيون": "slangtorch.slangtorch.getCurrentSessionVersion",
    "سلانجتورتش_سلانجتورتش_جلب_لاتيست_دير": "slangtorch.slangtorch.getLatestDir",
    "سلانجتورتش_سلانجتورتش_جلب_هاش": "slangtorch.slangtorch.getHash",
    "سلانجتورتش_سلانجتورتش_جلب_ور_إنشاء_فريد_دير": "slangtorch.slangtorch.getOrCreateUniqueDir",
    "سلانجتورتش_سلانجتورتش_حمّل_مودول": "slangtorch.slangtorch.loadModule",
    "سلانجتورتش_سلانجتورتش_دويس_بلاتفورم_الو_ريلود": "slangtorch.slangtorch.doesPlatformAllowReload",
    "سلانجتورتش_سلانجتورتش_كومبيل_اند_حمّل_مودول": "slangtorch.slangtorch.compileAndLoadModule",
    "سلانجتورتش_سلانجتورتش_كومبيل_سلانج": "slangtorch.slangtorch.compileSlang",
    "سلانجتورتش_سلانجتورتش_كونفيرت_نون_الفا_نوميريك_إلى_ونديرسكور": "slangtorch.slangtorch.convertNonAlphaNumericToUnderscore",
    "سلانجتورتش_سلانجتورتش_ماك_بويلد_دير_مسار": "slangtorch.slangtorch.makeBuildDirPath",
    "سلانجتورتش_سلانجتورتش_ماك_خيارات_قائمة": "slangtorch.slangtorch.makeOptionsList",
    "سلانجتورتش_سلانجتورتش_هل_ديريكتوري_ين_وس": "slangtorch.slangtorch.isDirectoryInUse",
    "سلانجتورتش_وتيل_بويلتين_ورابيرس_ديف_تينسور_عرض": "slangtorch.util.builtin_wrappers.DiffTensorView",
    "سلانجتورتش_وتيل_بويلتين_ورابيرس_ماك_اري_غلاف": "slangtorch.util.builtin_wrappers.make_array_wrapper",
    "سلانجتورتش_وتيل_بويلتين_ورابيرس_ماك_ديف_تينسور_عرض_غلاف": "slangtorch.util.builtin_wrappers.make_diff_tensor_view_wrapper",
    "سلانجتورتش_وتيل_بويلتين_ورابيرس_ماك_فيكتور_غلاف": "slangtorch.util.builtin_wrappers.make_vector_wrapper",
    "سلانجتورتش_وتيل_بويلتين_ورابيرس_ماك_ماتريكس_غلاف": "slangtorch.util.builtin_wrappers.make_matrix_wrapper",
    "سلانجتورتش_وتيل_غلاف_لاونتشابل_وبجيكت": "slangtorch.util.wrapper.LaunchableObject",
    "سلانجتورتش_وتيل_غلاف_لاونتشابل_وبجيكت_اوتو_لاونتش": "slangtorch.util.wrapper.LaunchableObject.autoLaunch",
    "سلانجتورتش_وتيل_غلاف_لاونتشابل_وبجيكت_لاونتش_إجمالي": "slangtorch.util.wrapper.LaunchableObject.launchTotal",
    "سلانجتورتش_وتيل_غلاف_لاونتشابل_وبجيكت_لاونتش_راو": "slangtorch.util.wrapper.LaunchableObject.launchRaw",
    "سلانجتورتش_وتيل_غلاف_ماك_نوع_غلاف": "slangtorch.util.wrapper.makeTypeWrapper",
    "سلانجتورتش_وتيل_غلاف_وراب_مودول": "slangtorch.util.wrapper.wrapModule",
    "سلانجتورتش_وتيل_غلاف_ورابيد_فونكتيون": "slangtorch.util.wrapper.WrappedFunction",
    "سلانجتورتش_وتيل_غلاف_ورابيد_فونكتيون_بروسيس_ارجليست": "slangtorch.util.wrapper.WrappedFunction.process_arglist",
    "سلانجتورتش_وتيل_غلاف_ورابيد_فونكتيون_بود": "slangtorch.util.wrapper.WrappedFunction.bwd",
    "سلانجتورتش_وتيل_غلاف_ورابيد_فونكتيون_فود": "slangtorch.util.wrapper.WrappedFunction.fwd",
    "سلانجتورتش_وتيل_غلاف_ورابيد_فونكتيون_كوارجس_إلى_ارجليست": "slangtorch.util.wrapper.WrappedFunction.kwargs_to_arglist",
    "سلانجتورتش_وتيل_كومبيل_جيت_كومبيل": "slangtorch.util.compile.jit_compile",
    "سلانجتورتش_وتيل_كومبيل_شغّل_نينجا": "slangtorch.util.compile.run_ninja",
    "سلانجتورتش_وتيل_كومبيل_نينجا_نتيجة": "slangtorch.util.compile.NinjaResult",
}

SLANGTORCH_CONSTS = {
    "سلانجتورتش_وتيل_كومبيل_IS_HIP_يكستينسيون": "slangtorch.util.compile.IS_HIP_EXTENSION",
    "سلانجتورتش_وتيل_كومبيل_IS_نوافذ": "slangtorch.util.compile.IS_WINDOWS",
    "سلانجتورتش_وتيل_كومبيل_TORCH_فيرسيون": "slangtorch.util.compile.TORCH_VERSION",
    "سلانجتورتش_وتيل_كومبيل_نينجا_نتيجة_BUILD_FAIL": "slangtorch.util.compile.NinjaResult.BUILD_FAIL",
    "سلانجتورتش_وتيل_كومبيل_نينجا_نتيجة_BUILD_سوكسيس": "slangtorch.util.compile.NinjaResult.BUILD_SUCCESS",
    "سلانجتورتش_وتيل_كومبيل_نينجا_نتيجة_NO_WORK_TO_DO": "slangtorch.util.compile.NinjaResult.NO_WORK_TO_DO",
}

IMPORT_MODULES = ['slangtorch', 'slangtorch.slangtorch', 'slangtorch.util.builtin_wrappers', 'slangtorch.util.compile', 'slangtorch.util.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:slangtorch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLANGTORCH_HELP = [
    "# slangtorch - مكتبة slangtorch للغة APL",
]

_SLANGTORCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slangtorch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLANGTORCH_CONSTS:
        return SLANGTORCH_CONSTS[word]
    if word in SLANGTORCH_FUNCS:
        return SLANGTORCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLANGTORCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLANGTORCH_TOKEN.sub(_slangtorch_replace, text)
