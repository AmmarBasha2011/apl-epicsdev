# مكتبة epicsdev للغة APL

مكتبة epicsdev للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `epicsdev`.

## التثبيت

```
عمار مكتبة تحميل epicsdev
```

أو من داخل مشروعك:

```apl
استورد epicsdev
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `epicsdev`، فلازم تكون متسطبة:

```
pip install epicsdev
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 26، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبيكسديف_بوتلوج_C` | `epicsdev.putlog.C_` | دالة |
| `يبيكسديف_بوتلوج_ضبط_فرّغ` | `epicsdev.putlog.set_dump` | دالة |
| `يبيكسديف_بوتلوج_مي_PV_ديفس` | `epicsdev.putlog.myPVDefs` | دالة |
| `يبيكسديف_بوتلوج_مين` | `epicsdev.putlog.main` | دالة |
| `يبيكسديف_يبيكسديف_C` | `epicsdev.epicsdev.C_` | دالة |
| `يبيكسديف_يبيكسديف_C_سيرفير_حالة_تشانجيد` | `epicsdev.epicsdev.C_.serverStateChanged` | دالة |
| `يبيكسديف_يبيكسديف_إنشاء_P_فس` | `epicsdev.epicsdev.create_PVs` | دالة |
| `يبيكسديف_يبيكسديف_إنشاء_بف_ديفس` | `epicsdev.epicsdev.create_pvDefs` | دالة |
| `يبيكسديف_يبيكسديف_اكتب_ذاكرة_مؤقتة` | `epicsdev.epicsdev.write_cache` | دالة |
| `يبيكسديف_يبيكسديف_برينت` | `epicsdev.epicsdev.printe` | دالة |
| `يبيكسديف_يبيكسديف_برينتف` | `epicsdev.epicsdev.printv` | دالة |
| `يبيكسديف_يبيكسديف_برينتف_2` | `epicsdev.epicsdev.printvv` | دالة |
| `يبيكسديف_يبيكسديف_برينتف_3` | `epicsdev.epicsdev.printv3` | دالة |
| `يبيكسديف_يبيكسديف_برينتو` | `epicsdev.epicsdev.printw` | دالة |
| `يبيكسديف_يبيكسديف_برينتي` | `epicsdev.epicsdev.printi` | دالة |
| `يبيكسديف_يبيكسديف_بف` | `epicsdev.epicsdev.pvv` | دالة |
| `يبيكسديف_يبيكسديف_بفوبج` | `epicsdev.epicsdev.pvobj` | دالة |
| `يبيكسديف_يبيكسديف_بوبليش` | `epicsdev.epicsdev.publish` | دالة |
| `يبيكسديف_يبيكسديف_جلب_اكتيف_تكب_كونيكتيونس` | `epicsdev.epicsdev.get_active_tcp_connections` | دالة |
| `يبيكسديف_يبيكسديف_سيرفير_حالة` | `epicsdev.epicsdev.serverState` | دالة |
| `يبيكسديف_يبيكسديف_ضبط_سيرفير` | `epicsdev.epicsdev.set_server` | دالة |
| `يبيكسديف_يبيكسديف_ضبط_فيربوس` | `epicsdev.epicsdev.set_verbose` | دالة |
| `يبيكسديف_يبيكسديف_كلينوب_سيرفير` | `epicsdev.epicsdev.cleanup_server` | دالة |
| `يبيكسديف_يبيكسديف_نوم` | `epicsdev.epicsdev.sleep` | دالة |
| `يبيكسديف_يبيكسديف_ينيت_سيرفير` | `epicsdev.epicsdev.init_server` | دالة |
| `يبيكسديف_يبيكسديف_ينيت_يبيكسديف` | `epicsdev.epicsdev.init_epicsdev` | دالة |
| `يبيكسديف_يبيكسديف_هوستنام` | `epicsdev.epicsdev.HOSTNAME` | ثابت |
