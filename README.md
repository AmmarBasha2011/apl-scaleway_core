Last updated: 2026-12-05

# مكتبة scaleway_core للغة APL

مكتبة scaleway_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scaleway_core`.

## التثبيت

```
عمار مكتبة تحميل scaleway_core
```

أو من داخل مشروعك:

```apl
استورد scaleway_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scaleway_core`، فلازم تكون متسطبة:

```
pip install scaleway-core
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 48، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكاليوي_كور_ابي_API` | `scaleway_core.api.API` | دالة |
| `سكاليوي_كور_ابي_API_لوجير` | `scaleway_core.api.APILogger` | دالة |
| `سكاليوي_كور_ابي_API_لوجير_سجل_ريسبونس` | `scaleway_core.api.APILogger.log_response` | دالة |
| `سكاليوي_كور_ابي_API_لوجير_سجل_ريكويست` | `scaleway_core.api.APILogger.log_request` | دالة |
| `سكاليوي_كور_ابي_سكاليوي_استثناء` | `scaleway_core.api.ScalewayException` | دالة |
| `سكاليوي_كور_ابي_فاليداتيون_خطأ` | `scaleway_core.api.ValidationError` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل` | `scaleway_core.profile.profile.Profile` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل_إعداد` | `scaleway_core.profile.profile.ProfileConfig` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل_جلب_افتراضي_إعداد_ديريكتوري` | `scaleway_core.profile.profile.Profile.get_default_config_directory` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل_جلب_افتراضي_إعداد_ملف_مسار` | `scaleway_core.profile.profile.Profile.get_default_config_file_path` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل_ديفاولتس` | `scaleway_core.profile.profile.ProfileDefaults` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل_فروم_إعداد_ملف` | `scaleway_core.profile.profile.Profile.from_config_file` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل_فروم_إعداد_ملف_اند_ينف` | `scaleway_core.profile.profile.Profile.from_config_file_and_env` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل_فروم_ينف` | `scaleway_core.profile.profile.Profile.from_env` | دالة |
| `سكاليوي_كور_بروفيل_بروفيل_بروفيل_ميرج` | `scaleway_core.profile.profile.Profile.merge` | دالة |
| `سكاليوي_كور_بريدج_تيميسيريس_مارشال_وقت_سيريس` | `scaleway_core.bridge.timeseries.marshal_TimeSeries` | دالة |
| `سكاليوي_كور_بريدج_تيميسيريس_مارشال_وقت_سيريس_بوينت` | `scaleway_core.bridge.timeseries.marshal_TimeSeriesPoint` | دالة |
| `سكاليوي_كور_بريدج_تيميسيريس_وقت_سيريس` | `scaleway_core.bridge.timeseries.TimeSeries` | دالة |
| `سكاليوي_كور_بريدج_تيميسيريس_وقت_سيريس_بوينت` | `scaleway_core.bridge.timeseries.TimeSeriesPoint` | دالة |
| `سكاليوي_كور_بريدج_تيميسيريس_ونمارشال_وقت_سيريس` | `scaleway_core.bridge.timeseries.unmarshal_TimeSeries` | دالة |
| `سكاليوي_كور_بريدج_تيميسيريس_ونمارشال_وقت_سيريس_بوينت` | `scaleway_core.bridge.timeseries.unmarshal_TimeSeriesPoint` | دالة |
| `سكاليوي_كور_بريدج_ديسيمال_مارشال_ديسيمال` | `scaleway_core.bridge.decimal.marshal_Decimal` | دالة |
| `سكاليوي_كور_بريدج_ديسيمال_ونمارشال_ديسيمال` | `scaleway_core.bridge.decimal.unmarshal_Decimal` | دالة |
| `سكاليوي_كور_بريدج_سكوفيل_سكو_ملف` | `scaleway_core.bridge.scwfile.ScwFile` | دالة |
| `سكاليوي_كور_بريدج_سكوفيل_مارشال_سكو_ملف` | `scaleway_core.bridge.scwfile.marshal_ScwFile` | دالة |
| `سكاليوي_كور_بريدج_سكوفيل_ونمارشال_سكو_ملف` | `scaleway_core.bridge.scwfile.unmarshal_ScwFile` | دالة |
| `سكاليوي_كور_بريدج_سيرفيسينفو_سيرفيك_معلومات` | `scaleway_core.bridge.serviceinfo.ServiceInfo` | دالة |
| `سكاليوي_كور_بريدج_سيرفيسينفو_مارشال_سيرفيك_معلومات` | `scaleway_core.bridge.serviceinfo.marshal_ServiceInfo` | دالة |
| `سكاليوي_كور_بريدج_سيرفيسينفو_ونمارشال_سيرفيك_معلومات` | `scaleway_core.bridge.serviceinfo.unmarshal_ServiceInfo` | دالة |
| `سكاليوي_كور_بريدج_موني_مارشال_موني` | `scaleway_core.bridge.money.marshal_Money` | دالة |
| `سكاليوي_كور_بريدج_موني_موني` | `scaleway_core.bridge.money.Money` | دالة |
| `سكاليوي_كور_بريدج_موني_ونمارشال_موني` | `scaleway_core.bridge.money.unmarshal_Money` | دالة |
| `سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_اكسيس_مفتاح` | `scaleway_core.validations.string_validation.is_access_key` | دالة |
| `سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_بروجيكت_يد` | `scaleway_core.validations.string_validation.is_project_id` | دالة |
| `سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_ريجيون` | `scaleway_core.validations.string_validation.is_region` | دالة |
| `سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_زون` | `scaleway_core.validations.string_validation.is_zone` | دالة |
| `سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_سيكريت_مفتاح` | `scaleway_core.validations.string_validation.is_secret_key` | دالة |
| `سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_ورجانيزاتيون_يد` | `scaleway_core.validations.string_validation.is_organization_id` | دالة |
| `سكاليوي_كور_فاليداتيونس_نص_فاليداتيون_هل_ورل` | `scaleway_core.validations.string_validation.is_url` | دالة |
| `سكاليوي_كور_كلينت_كلينت` | `scaleway_core.client.Client` | دالة |
| `سكاليوي_كور_كلينت_كلينت_فاليدات` | `scaleway_core.client.Client.validate` | دالة |
| `سكاليوي_كور_كلينت_كلينت_فاليدات_سيتينجس` | `scaleway_core.client.Client.validate_settings` | دالة |
| `سكاليوي_كور_كلينت_كلينت_فاليدات_كريدينتيالس` | `scaleway_core.client.Client.validate_credentials` | دالة |
| `سكاليوي_كور_كلينت_كلينت_فروم_بروفيل` | `scaleway_core.client.Client.from_profile` | دالة |
| `سكاليوي_كور_وتيلس_سترينوميتا_نص_ينوم_ميتا` | `scaleway_core.utils.strenummeta.StrEnumMeta` | دالة |
| `سكاليوي_كور_وتيلس_ويتير_انتظار_فور_خيارات` | `scaleway_core.utils.waiter.WaitForOptions` | دالة |
| `سكاليوي_كور_وتيلس_ويتير_انتظار_فور_ريساورك` | `scaleway_core.utils.waiter.wait_for_resource` | دالة |
| `سكاليوي_كور_وتيلس_ويتير_انتظار_فور_ريساورك_اسينك` | `scaleway_core.utils.waiter.wait_for_resource_async` | دالة |
| `سكاليوي_كور_بروفيل_ENV_KEY_SCW_API_URL` | `scaleway_core.profile.ENV_KEY_SCW_API_URL` | ثابت |
| `سكاليوي_كور_بروفيل_ENV_KEY_SCW_إعداد_PATH` | `scaleway_core.profile.ENV_KEY_SCW_CONFIG_PATH` | ثابت |
| `سكاليوي_كور_بروفيل_ENV_KEY_SCW_افتراضي_ZONE` | `scaleway_core.profile.ENV_KEY_SCW_DEFAULT_ZONE` | ثابت |
| `سكاليوي_كور_بروفيل_ENV_KEY_SCW_افتراضي_بروجيكت_ID` | `scaleway_core.profile.ENV_KEY_SCW_DEFAULT_PROJECT_ID` | ثابت |
| `سكاليوي_كور_بروفيل_ENV_KEY_SCW_افتراضي_ريجيون` | `scaleway_core.profile.ENV_KEY_SCW_DEFAULT_REGION` | ثابت |
| `سكاليوي_كور_بروفيل_ENV_KEY_SCW_افتراضي_ورجانيزاتيون_ID` | `scaleway_core.profile.ENV_KEY_SCW_DEFAULT_ORGANIZATION_ID` | ثابت |
| `سكاليوي_كور_بروفيل_ENV_KEY_SCW_اكسيس_KEY` | `scaleway_core.profile.ENV_KEY_SCW_ACCESS_KEY` | ثابت |
| `سكاليوي_كور_بروفيل_ENV_KEY_SCW_سيكريت_KEY` | `scaleway_core.profile.ENV_KEY_SCW_SECRET_KEY` | ثابت |
| `سكاليوي_كور_بروفيل_بروفيل_ENV_KEY_SCW_إعداد_PATH` | `scaleway_core.profile.profile.ENV_KEY_SCW_CONFIG_PATH` | ثابت |
| `سكاليوي_كور_بروفيل_بروفيل_ENV_KEY_SCW_بروفيل` | `scaleway_core.profile.profile.ENV_KEY_SCW_PROFILE` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_API_URL` | `scaleway_core.profile.env.ENV_KEY_SCW_API_URL` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_إعداد_PATH` | `scaleway_core.profile.env.ENV_KEY_SCW_CONFIG_PATH` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_افتراضي_ZONE` | `scaleway_core.profile.env.ENV_KEY_SCW_DEFAULT_ZONE` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_افتراضي_بروجيكت_ID` | `scaleway_core.profile.env.ENV_KEY_SCW_DEFAULT_PROJECT_ID` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_افتراضي_ريجيون` | `scaleway_core.profile.env.ENV_KEY_SCW_DEFAULT_REGION` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_افتراضي_ورجانيزاتيون_ID` | `scaleway_core.profile.env.ENV_KEY_SCW_DEFAULT_ORGANIZATION_ID` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_اكسيس_KEY` | `scaleway_core.profile.env.ENV_KEY_SCW_ACCESS_KEY` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_بروفيل` | `scaleway_core.profile.env.ENV_KEY_SCW_PROFILE` | ثابت |
| `سكاليوي_كور_بروفيل_ينف_ENV_KEY_SCW_سيكريت_KEY` | `scaleway_core.profile.env.ENV_KEY_SCW_SECRET_KEY` | ثابت |
| `سكاليوي_كور_بريدج_ريجيون_ريجيون_FR_PAR` | `scaleway_core.bridge.region.REGION_FR_PAR` | ثابت |
| `سكاليوي_كور_بريدج_ريجيون_ريجيون_NL_AMS` | `scaleway_core.bridge.region.REGION_NL_AMS` | ثابت |
| `سكاليوي_كور_بريدج_ريجيون_ريجيون_PL_WAW` | `scaleway_core.bridge.region.REGION_PL_WAW` | ثابت |
| `سكاليوي_كور_بريدج_زون_ZONE_FR_PAR_1` | `scaleway_core.bridge.zone.ZONE_FR_PAR_1` | ثابت |
| `سكاليوي_كور_بريدج_زون_ZONE_FR_PAR_2` | `scaleway_core.bridge.zone.ZONE_FR_PAR_2` | ثابت |
| `سكاليوي_كور_بريدج_زون_ZONE_FR_PAR_3` | `scaleway_core.bridge.zone.ZONE_FR_PAR_3` | ثابت |
| `سكاليوي_كور_بريدج_زون_ZONE_NL_AMS_1` | `scaleway_core.bridge.zone.ZONE_NL_AMS_1` | ثابت |
| `سكاليوي_كور_بريدج_زون_ZONE_NL_AMS_2` | `scaleway_core.bridge.zone.ZONE_NL_AMS_2` | ثابت |
| `سكاليوي_كور_بريدج_زون_ZONE_NL_AMS_3` | `scaleway_core.bridge.zone.ZONE_NL_AMS_3` | ثابت |
| `سكاليوي_كور_بريدج_زون_ZONE_PL_WAW_1` | `scaleway_core.bridge.zone.ZONE_PL_WAW_1` | ثابت |
| `سكاليوي_كور_بريدج_زون_ZONE_PL_WAW_2` | `scaleway_core.bridge.zone.ZONE_PL_WAW_2` | ثابت |
