Last updated: 2026-12-01

# مكتبة inflect للغة APL

الجمع والأرقام الإنجليزية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `inflect`.

## التثبيت

```
عمار مكتبة تحميل inflect
```

أو من داخل مشروعك:

```apl
استورد inflect
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `inflect`، فلازم تكون متسطبة:

```
pip install inflect
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 59، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انفليكت_باد_تشونكينج_خيار_خطأ` | `inflect.BadChunkingOptionError` | دالة |
| `انفليكت_باد_جيندير_خطأ` | `inflect.BadGenderError` | دالة |
| `انفليكت_باد_رك_ملف_خطأ` | `inflect.BadRcFileError` | دالة |
| `انفليكت_باد_نوم_قيمة_خطأ` | `inflect.BadNumValueError` | دالة |
| `انفليكت_باد_وسير_ديفينيد_باتيرن_خطأ` | `inflect.BadUserDefinedPatternError` | دالة |
| `انفليكت_بيسيز` | `inflect.bysize` | دالة |
| `انفليكت_جلب_سي_برون` | `inflect.get_si_pron` | دالة |
| `انفليكت_جوينستيم` | `inflect.joinstem` | دالة |
| `انفليكت_كلمات` | `inflect.Words` | دالة |
| `انفليكت_كلمة` | `inflect.Word` | دالة |
| `انفليكت_ماك_بل_سي_ليستس` | `inflect.make_pl_si_lists` | دالة |
| `انفليكت_نوم_اوت_من_مدى_خطأ` | `inflect.NumOutOfRangeError` | دالة |
| `انفليكت_ونكنون_كلاسيكال_نمط_خطأ` | `inflect.UnknownClassicalModeError` | دالة |
| `انفليكت_ينجين` | `inflect.engine` | دالة |
| `انفليكت_ينجين_ا` | `inflect.engine.a` | دالة |
| `انفليكت_ينجين_اربط` | `inflect.engine.join` | دالة |
| `انفليكت_ينجين_ان` | `inflect.engine.an` | دالة |
| `انفليكت_ينجين_بريسينت_بارتيسيبل` | `inflect.engine.present_participle` | دالة |
| `انفليكت_ينجين_بلورال` | `inflect.engine.plural` | دالة |
| `انفليكت_ينجين_بلورال_ادج` | `inflect.engine.plural_adj` | دالة |
| `انفليكت_ينجين_بلورال_فيرب` | `inflect.engine.plural_verb` | دالة |
| `انفليكت_ينجين_بلورال_ناون` | `inflect.engine.plural_noun` | دالة |
| `انفليكت_ينجين_بوستبروسيس` | `inflect.engine.postprocess` | دالة |
| `انفليكت_ينجين_ترتيبي` | `inflect.engine.ordinal` | دالة |
| `انفليكت_ينجين_تشيكبات` | `inflect.engine.checkpat` | دالة |
| `انفليكت_ينجين_تشيكباتبلورال` | `inflect.engine.checkpatplural` | دالة |
| `انفليكت_ينجين_تينسوب` | `inflect.engine.tensub` | دالة |
| `انفليكت_ينجين_تينفن` | `inflect.engine.tenfn` | دالة |
| `انفليكت_ينجين_جلب_عدد` | `inflect.engine.get_count` | دالة |
| `انفليكت_ينجين_جمّع_1_بسوب` | `inflect.engine.group1bsub` | دالة |
| `انفليكت_ينجين_جمّع_1_سوب` | `inflect.engine.group1sub` | دالة |
| `انفليكت_ينجين_جمّع_2_سوب` | `inflect.engine.group2sub` | دالة |
| `انفليكت_ينجين_جمّع_3_سوب` | `inflect.engine.group3sub` | دالة |
| `انفليكت_ينجين_جيندير` | `inflect.engine.gender` | دالة |
| `انفليكت_ينجين_ديفا` | `inflect.engine.defa` | دالة |
| `انفليكت_ينجين_ديفادج` | `inflect.engine.defadj` | دالة |
| `انفليكت_ينجين_ديفان` | `inflect.engine.defan` | دالة |
| `انفليكت_ينجين_ديفناون` | `inflect.engine.defnoun` | دالة |
| `انفليكت_ينجين_ديفيرب` | `inflect.engine.defverb` | دالة |
| `انفليكت_ينجين_رقم_إلى_كلمات` | `inflect.engine.number_to_words` | دالة |
| `انفليكت_ينجين_رقم_إلى_كورينسي` | `inflect.engine.number_to_currency` | دالة |
| `انفليكت_ينجين_سينجولار_ناون` | `inflect.engine.singular_noun` | دالة |
| `انفليكت_ينجين_قسّم_كلمة` | `inflect.engine.partition_word` | دالة |
| `انفليكت_ينجين_كلاسيكال` | `inflect.engine.classical` | دالة |
| `انفليكت_ينجين_كومبار` | `inflect.engine.compare` | دالة |
| `انفليكت_ينجين_كومبار_ادجس` | `inflect.engine.compare_adjs` | دالة |
| `انفليكت_ينجين_كومبار_فيربس` | `inflect.engine.compare_verbs` | دالة |
| `انفليكت_ينجين_كومبار_ناونس` | `inflect.engine.compare_nouns` | دالة |
| `انفليكت_ينجين_ميلفن` | `inflect.engine.millfn` | دالة |
| `انفليكت_ينجين_نو` | `inflect.engine.no` | دالة |
| `انفليكت_ينجين_نوم` | `inflect.engine.num` | دالة |
| `انفليكت_ينجين_هوندسوب` | `inflect.engine.hundsub` | دالة |
| `انفليكت_ينجين_هوندفن` | `inflect.engine.hundfn` | دالة |
| `انفليكت_ينجين_ود_طابق` | `inflect.engine.ud_match` | دالة |
| `انفليكت_ينجين_ونيتسوب` | `inflect.engine.unitsub` | دالة |
| `انفليكت_ينجين_ونيتفن` | `inflect.engine.unitfn` | دالة |
| `انفليكت_ينجين_ينفليكت` | `inflect.engine.inflect` | دالة |
| `انفليكت_ينجين_ينورد` | `inflect.engine.enword` | دالة |
| `انفليكت_ينكلوس` | `inflect.enclose` | دالة |
| `انفليكت_ROUND_HALF_UP` | `inflect.ROUND_HALF_UP` | ثابت |
