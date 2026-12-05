"""مولّد تلقائياً — مكتبة scaleway_core لـ APL.

مكتبة scaleway_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scaleway_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCALEWAY_CORE_FUNCS = {
    "سكاليوي_كور_ابي_API": "scaleway_core.api.API",
    "سكاليوي_كور_ابي_API_لوجير": "scaleway_core.api.APILogger",
    "سكاليوي_كور_ابي_API_لوجير_سجل_ريسبونس": "scaleway_core.api.APILogger.log_response",
    "سكاليوي_كور_ابي_API_لوجير_سجل_ريكويست": "scaleway_core.api.APILogger.log_request",
    "سكاليوي_كور_ابي_سكاليوي_استثناء": "scaleway_core.api.ScalewayException",
    "سكاليوي_كور_ابي_فاليداتيون_خطأ": "scaleway_core.api.ValidationError",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل": "scaleway_core.profile.profile.Profile",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل_إعداد": "scaleway_core.profile.profile.ProfileConfig",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل_جلب_افتراضي_إعداد_ديريكتوري": "scaleway_core.profile.profile.Profile.get_default_config_directory",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل_جلب_افتراضي_إعداد_ملف_مسار": "scaleway_core.profile.profile.Profile.get_default_config_file_path",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل_ديفاولتس": "scaleway_core.profile.profile.ProfileDefaults",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل_فروم_إعداد_ملف": "scaleway_core.profile.profile.Profile.from_config_file",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل_فروم_إعداد_ملف_اند_ينف": "scaleway_core.profile.profile.Profile.from_config_file_and_env",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل_فروم_ينف": "scaleway_core.profile.profile.Profile.from_env",
    "سكاليوي_كور_بروفيل_بروفيل_بروفيل_ميرج": "scaleway_core.profile.profile.Profile.merge",
    "سكاليوي_كور_بريدج_تيميسيريس_مارشال_وقت_سيريس": "scaleway_core.bridge.timeseries.marshal_TimeSeries",
    "سكاليوي_كور_بريدج_تيميسيريس_مارشال_وقت_سيريس_بوينت": "scaleway_core.bridge.timeseries.marshal_TimeSeriesPoint",
    "سكاليوي_كور_بريدج_تيميسيريس_وقت_سيريس": "scaleway_core.bridge.timeseries.TimeSeries",
    "سكاليوي_كور_بريدج_تيميسيريس_وقت_سيريس_بوينت": "scaleway_core.bridge.timeseries.TimeSeriesPoint",
    "سكاليوي_كور_بريدج_تيميسيريس_ونمارشال_وقت_سيريس": "scaleway_core.bridge.timeseries.unmarshal_TimeSeries",
    "سكاليوي_كور_بريدج_تيميسيريس_ونمارشال_وقت_سيريس_بوينت": "scaleway_core.bridge.timeseries.unmarshal_TimeSeriesPoint",
    "سكاليوي_كور_بريدج_ديسيمال_مارشال_ديسيمال": "scaleway_core.bridge.decimal.marshal_Decimal",
    "سكاليوي_كور_بريدج_ديسيمال_ونمارشال_ديسيمال": "scaleway_core.bridge.decimal.unmarshal_Decimal",
    "سكاليوي_كور_بريدج_سكوفيل_سكو_ملف": "scaleway_core.bridge.scwfile.ScwFile",
    "سكاليوي_كور_بريدج_سكوفيل_مارشال_سكو_ملف": "scaleway_core.bridge.scwfile.marshal_ScwFile",
    "سكاليوي_كور_بريدج_سكوفيل_ونمارشال_سكو_ملف": "scaleway_core.bridge.scwfile.unmarshal_ScwFile",
    "سكاليوي_كور_بريدج_سيرفيسينفو_سيرفيك_معلومات": "scaleway_core.bridge.serviceinfo.ServiceInfo",
    "سكاليوي_كور_بريدج_سيرفيسينفو_مارشال_سيرفيك_معلومات": "scaleway_core.bridge.serviceinfo.marshal_ServiceInfo",
    "سكاليوي_كور_بريدج_سيرفيسينفو_ونمارشال_سيرفيك_معلومات": "scaleway_core.bridge.serviceinfo.unmarshal_ServiceInfo",
    "سكاليوي_كور_بريدج_موني_مارشال_موني": "scaleway_core.bridge.money.marshal_Money",
    "سكاليوي_كور_بريدج_موني_موني": "scaleway_core.bridge.money.Money",
    "سكاليوي_كور_بريدج_موني_ونمارشال_موني": "scaleway_core.bridge.money.unmarshal_Money",
    "سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_اكسيس_مفتاح": "scaleway_core.validations.string_validation.is_access_key",
    "سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_بروجيكت_يد": "scaleway_core.validations.string_validation.is_project_id",
    "سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_ريجيون": "scaleway_core.validations.string_validation.is_region",
    "سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_زون": "scaleway_core.validations.string_validation.is_zone",
    "سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_سيكريت_مفتاح": "scaleway_core.validations.string_validation.is_secret_key",
    "سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_ورجانيزاتيون_يد": "scaleway_core.validations.string_validation.is_organization_id",
    "سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_ورل": "scaleway_core.validations.string_validation.is_url",
    "سكاليوي_كور_كلينت_كلينت": "scaleway_core.client.Client",
    "سكاليوي_كور_كلينت_كلينت_فاليدات": "scaleway_core.client.Client.validate",
    "سكاليوي_كور_كلينت_كلينت_فاليدات_سيتينجس": "scaleway_core.client.Client.validate_settings",
    "سكاليوي_كور_كلينت_كلينت_فاليدات_كريدينتيالس": "scaleway_core.client.Client.validate_credentials",
    "سكاليوي_كور_كلينت_كلينت_فروم_بروفيل": "scaleway_core.client.Client.from_profile",
    "سكاليوي_كور_وتيلس_سترينوميتا_نص_ينوم_ميتا": "scaleway_core.utils.strenummeta.StrEnumMeta",
    "سكاليوي_كور_وتيلس_ويتير_انتظار_فور_خيارات": "scaleway_core.utils.waiter.WaitForOptions",
    "سكاليوي_كور_وتيلس_ويتير_انتظار_فور_ريساورك": "scaleway_core.utils.waiter.wait_for_resource",
    "سكاليوي_كور_وتيلس_ويتير_انتظار_فور_ريساورك_اسينك": "scaleway_core.utils.waiter.wait_for_resource_async",
}

SCALEWAY_CORE_CONSTS = {
    "سكاليوي_كور_بروفيل_ENV_KEY_SCW_API_URL": "scaleway_core.profile.ENV_KEY_SCW_API_URL",
    "سكاليوي_كور_بروفيل_ENV_KEY_SCW_إعداد_PATH": "scaleway_core.profile.ENV_KEY_SCW_CONFIG_PATH",
    "سكاليوي_كور_بروفيل_ENV_KEY_SCW_افتراضي_ZONE": "scaleway_core.profile.ENV_KEY_SCW_DEFAULT_ZONE",
    "سكاليوي_كور_بروفيل_ENV_KEY_SCW_افتراضي_بروجيكت_ID": "scaleway_core.profile.ENV_KEY_SCW_DEFAULT_PROJECT_ID",
    "سكاليوي_كور_بروفيل_ENV_KEY_SCW_افتراضي_ريجيون": "scaleway_core.profile.ENV_KEY_SCW_DEFAULT_REGION",
    "سكاليوي_كور_بروفيل_ENV_KEY_SCW_افتراضي_ورجانيزاتيون_ID": "scaleway_core.profile.ENV_KEY_SCW_DEFAULT_ORGANIZATION_ID",
    "سكاليوي_كور_بروفيل_ENV_KEY_SCW_اكسيس_KEY": "scaleway_core.profile.ENV_KEY_SCW_ACCESS_KEY",
    "سكاليوي_كور_بروفيل_ENV_KEY_SCW_سيكريت_KEY": "scaleway_core.profile.ENV_KEY_SCW_SECRET_KEY",
    "سكاليوي_كور_بروفيل_بروفيل_ENV_KEY_SCW_إعداد_PATH": "scaleway_core.profile.profile.ENV_KEY_SCW_CONFIG_PATH",
    "سكاليوي_كور_بروفيل_بروفيل_ENV_KEY_SCW_بروفيل": "scaleway_core.profile.profile.ENV_KEY_SCW_PROFILE",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_API_URL": "scaleway_core.profile.env.ENV_KEY_SCW_API_URL",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_إعداد_PATH": "scaleway_core.profile.env.ENV_KEY_SCW_CONFIG_PATH",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_افتراضي_ZONE": "scaleway_core.profile.env.ENV_KEY_SCW_DEFAULT_ZONE",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_افتراضي_بروجيكت_ID": "scaleway_core.profile.env.ENV_KEY_SCW_DEFAULT_PROJECT_ID",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_افتراضي_ريجيون": "scaleway_core.profile.env.ENV_KEY_SCW_DEFAULT_REGION",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_افتراضي_ورجانيزاتيون_ID": "scaleway_core.profile.env.ENV_KEY_SCW_DEFAULT_ORGANIZATION_ID",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_اكسيس_KEY": "scaleway_core.profile.env.ENV_KEY_SCW_ACCESS_KEY",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_بروفيل": "scaleway_core.profile.env.ENV_KEY_SCW_PROFILE",
    "سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_سيكريت_KEY": "scaleway_core.profile.env.ENV_KEY_SCW_SECRET_KEY",
    "سكاليوي_كور_بريدج_ريجيون_ريجيون_FR_PAR": "scaleway_core.bridge.region.REGION_FR_PAR",
    "سكاليوي_كور_بريدج_ريجيون_ريجيون_NL_AMS": "scaleway_core.bridge.region.REGION_NL_AMS",
    "سكاليوي_كور_بريدج_ريجيون_ريجيون_PL_WAW": "scaleway_core.bridge.region.REGION_PL_WAW",
    "سكاليوي_كور_بريدج_زون_ZONE_FR_PAR_1": "scaleway_core.bridge.zone.ZONE_FR_PAR_1",
    "سكاليوي_كور_بريدج_زون_ZONE_FR_PAR_2": "scaleway_core.bridge.zone.ZONE_FR_PAR_2",
    "سكاليوي_كور_بريدج_زون_ZONE_FR_PAR_3": "scaleway_core.bridge.zone.ZONE_FR_PAR_3",
    "سكاليوي_كور_بريدج_زون_ZONE_NL_AMS_1": "scaleway_core.bridge.zone.ZONE_NL_AMS_1",
    "سكاليوي_كور_بريدج_زون_ZONE_NL_AMS_2": "scaleway_core.bridge.zone.ZONE_NL_AMS_2",
    "سكاليوي_كور_بريدج_زون_ZONE_NL_AMS_3": "scaleway_core.bridge.zone.ZONE_NL_AMS_3",
    "سكاليوي_كور_بريدج_زون_ZONE_PL_WAW_1": "scaleway_core.bridge.zone.ZONE_PL_WAW_1",
    "سكاليوي_كور_بريدج_زون_ZONE_PL_WAW_2": "scaleway_core.bridge.zone.ZONE_PL_WAW_2",
}

IMPORT_MODULES = ['scaleway_core', 'scaleway_core.api', 'scaleway_core.bridge.decimal', 'scaleway_core.bridge.money', 'scaleway_core.bridge.region', 'scaleway_core.bridge.scwfile', 'scaleway_core.bridge.serviceinfo', 'scaleway_core.bridge.timeseries', 'scaleway_core.bridge.zone', 'scaleway_core.client', 'scaleway_core.profile', 'scaleway_core.profile.env', 'scaleway_core.profile.profile', 'scaleway_core.utils.fetch_all_pages', 'scaleway_core.utils.project_or_organization_id', 'scaleway_core.utils.random_name', 'scaleway_core.utils.resolve_one_of', 'scaleway_core.utils.strenummeta', 'scaleway_core.utils.validate_path_param', 'scaleway_core.utils.waiter', 'scaleway_core.validations.string_validation']
IMPORT_CHECK = r"(?<![\w.])(?:scaleway_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCALEWAY_CORE_HELP = [
    "# scaleway_core - مكتبة scaleway_core للغة APL",
]

_SCALEWAY_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scaleway_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCALEWAY_CORE_CONSTS:
        return SCALEWAY_CORE_CONSTS[word]
    if word in SCALEWAY_CORE_FUNCS:
        return SCALEWAY_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCALEWAY_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCALEWAY_CORE_TOKEN.sub(_scaleway_core_replace, text)
