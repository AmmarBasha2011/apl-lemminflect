Last updated: 2026-12-05

# مكتبة lemminflect للغة APL

مكتبة lemminflect للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lemminflect`.

## التثبيت

```
عمار مكتبة تحميل lemminflect
```

أو من داخل مشروعك:

```apl
استورد lemminflect
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lemminflect`، فلازم تكون متسطبة:

```
pip install lemminflect
```

## الكلمات اللي بتضيفها

**174 عنصراً عربياً** (الدوال: 123، الثوابت: 51).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليمينفليكت_جلب_كل_ليماس` | `lemminflect.getAllLemmas` | دالة |
| `ليمينفليكت_جلب_كل_ليماس_OOV` | `lemminflect.getAllLemmasOOV` | دالة |
| `ليمينفليكت_جلب_كل_ينفليكتيونس` | `lemminflect.getAllInflections` | دالة |
| `ليمينفليكت_جلب_كل_ينفليكتيونس_OOV` | `lemminflect.getAllInflectionsOOV` | دالة |
| `ليمينفليكت_جلب_ليما` | `lemminflect.getLemma` | دالة |
| `ليمينفليكت_جلب_ينفليكتيون` | `lemminflect.getInflection` | دالة |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح` | `lemminflect.slexicon.SKey.SKey` | دالة |
| `ليمينفليكت_سليكسيكون_سبيسياليست_يكستراكتور_سبيسياليست_يكستراكتور` | `lemminflect.slexicon.SPECIALISTExtractor.SPECIALISTExtractor` | دالة |
| `ليمينفليكت_سليكسيكون_سبيسياليست_يكستراكتور_سبيسياليست_يكستراكتور_يكستراكت` | `lemminflect.slexicon.SPECIALISTExtractor.SPECIALISTExtractor.extract` | دالة |
| `ليمينفليكت_سليكسيكون_سبيسياليست_ينتري_اوكس_مود_فاريانت` | `lemminflect.slexicon.SPECIALISTEntry.AuxModVariant` | دالة |
| `ليمينفليكت_سليكسيكون_سبيسياليست_ينتري_سبيسياليست_ينتري` | `lemminflect.slexicon.SPECIALISTEntry.SPECIALISTEntry` | دالة |
| `ليمينفليكت_سليكسيكون_سبيسياليست_ينتري_سبيسياليست_ينتري_جلب_نص` | `lemminflect.slexicon.SPECIALISTEntry.SPECIALISTEntry.getString` | دالة |
| `ليمينفليكت_سليكسيكون_سبيسياليست_ينتري_ستاندارد_فاريانت` | `lemminflect.slexicon.SPECIALISTEntry.StandardVariant` | دالة |
| `ليمينفليكت_ضبط_وس_ينتيرنال_ليماتيزير` | `lemminflect.setUseInternalLemmatizer` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_K_ينفير` | `lemminflect.kmodels.KInfer.KInfer` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_K_ينفير_جلب_اوتبوت_ينوم` | `lemminflect.kmodels.KInfer.KInfer.getOutputEnum` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_K_ينفير_شغّل` | `lemminflect.kmodels.KInfer.KInfer.run` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_K_ينفير_ويث_كيراس` | `lemminflect.kmodels.KInfer.KInferWithKeras` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_K_ينفير_ويث_كيراس_شغّل` | `lemminflect.kmodels.KInfer.KInferWithKeras.run` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_K_ينفير_ويث_نومبي` | `lemminflect.kmodels.KInfer.KInferWithNumpy` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_K_ينفير_ويث_نومبي_شغّل` | `lemminflect.kmodels.KInfer.KInferWithNumpy.run` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_ابلي_اكتيفاتيون` | `lemminflect.kmodels.KInfer.applyActivation` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_جلب_K_ينفير_ينستانك` | `lemminflect.kmodels.KInfer.getKInferInstance` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_ريلو` | `lemminflect.kmodels.KInfer.relu` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_سطّح` | `lemminflect.kmodels.KInfer.flatten` | دالة |
| `ليمينفليكت_كموديلس_K_ينفير_سوفتماكس` | `lemminflect.kmodels.KInfer.softmax` | دالة |
| `ليمينفليكت_كموديلس_كيراس_موديل_حد_TF_ميم` | `lemminflect.kmodels.KerasModel.limitTFMem` | دالة |
| `ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل` | `lemminflect.kmodels.KerasModel.KerasModel` | دالة |
| `ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل_جلب_ينبوت_شاب` | `lemminflect.kmodels.KerasModel.KerasModel.getInputShape` | دالة |
| `ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل_حمّل` | `lemminflect.kmodels.KerasModel.KerasModel.load` | دالة |
| `ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل_ساف` | `lemminflect.kmodels.KerasModel.KerasModel.save` | دالة |
| `ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل_شغّل` | `lemminflect.kmodels.KerasModel.KerasModel.run` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_كلاسيس_موديل_ليما_كلاسيس` | `lemminflect.kmodels.ModelLemmaClasses.ModelLemmaClasses` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_كلاسيس_موديل_ليما_كلاسيس_جلب_رول_فهرس` | `lemminflect.kmodels.ModelLemmaClasses.ModelLemmaClasses.getRuleIndex` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_كلاسيس_موديل_ليما_كلاسيس_ساف_فروم_رول_توبليس` | `lemminflect.kmodels.ModelLemmaClasses.ModelLemmaClasses.saveFromRuleTuples` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_كلاسيس_موديل_ليما_كلاسيس_كومبوت_سوفيكس_رول` | `lemminflect.kmodels.ModelLemmaClasses.ModelLemmaClasses.computeSuffixRule` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_موديل_ليما` | `lemminflect.kmodels.ModelLemma.ModelLemma` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_موديل_ليما_إنشاء` | `lemminflect.kmodels.ModelLemma.ModelLemma.create` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_موديل_ليما_ترين` | `lemminflect.kmodels.ModelLemma.ModelLemma.train` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات` | `lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات_جلب_ليتير_كلاسيس` | `lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData.getLetterClasses` | دالة |
| `ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات_كلمة_إلى_فيك` | `lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData.wordToVec` | دالة |
| `ليمينفليكت_كموديلس_موديل_ينفل_موديل_ينفل` | `lemminflect.kmodels.ModelInfl.ModelInfl` | دالة |
| `ليمينفليكت_كموديلس_موديل_ينفل_موديل_ينفل_إنشاء` | `lemminflect.kmodels.ModelInfl.ModelInfl.create` | دالة |
| `ليمينفليكت_كموديلس_موديل_ينفل_موديل_ينفل_ترين` | `lemminflect.kmodels.ModelInfl.ModelInfl.train` | دالة |
| `ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات` | `lemminflect.kmodels.ModelInflInData.ModelInflInData` | دالة |
| `ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات_جلب_ليتير_كلاسيس` | `lemminflect.kmodels.ModelInflInData.ModelInflInData.getLetterClasses` | دالة |
| `ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات_كلمة_إلى_فيك` | `lemminflect.kmodels.ModelInflInData.ModelInflInData.wordToVec` | دالة |
| `ليمينفليكت_كوديكس_فورمس_تابل_فورمس_تابل` | `lemminflect.codecs.FormsTable.FormsTable` | دالة |
| `ليمينفليكت_كوديكس_ليما_LU_كوديك_ليما_LU_كوديك` | `lemminflect.codecs.LemmaLUCodec.LemmaLUCodec` | دالة |
| `ليمينفليكت_كوديكس_ليما_LU_كوديك_ليما_LU_كوديك_إلى_نص` | `lemminflect.codecs.LemmaLUCodec.LemmaLUCodec.toString` | دالة |
| `ليمينفليكت_كوديكس_ليما_LU_كوديك_ليما_LU_كوديك_حمّل` | `lemminflect.codecs.LemmaLUCodec.LemmaLUCodec.load` | دالة |
| `ليمينفليكت_كوديكس_ليما_LU_كوديك_ليما_LU_كوديك_فروم_نص` | `lemminflect.codecs.LemmaLUCodec.LemmaLUCodec.fromString` | دالة |
| `ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ليما_T_كورب_ملف_كوديك` | `lemminflect.codecs.LemmaTCorpFileCodec.LemmaTCorpFileCodec` | دالة |
| `ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ليما_T_كورب_ملف_كوديك_إلى_نص` | `lemminflect.codecs.LemmaTCorpFileCodec.LemmaTCorpFileCodec.toString` | دالة |
| `ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ليما_T_كورب_ملف_كوديك_حمّل` | `lemminflect.codecs.LemmaTCorpFileCodec.LemmaTCorpFileCodec.load` | دالة |
| `ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ليما_T_كورب_ملف_كوديك_فروم_نص` | `lemminflect.codecs.LemmaTCorpFileCodec.LemmaTCorpFileCodec.fromString` | دالة |
| `ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ينتري` | `lemminflect.codecs.LemmaTCorpFileCodec.Entry` | دالة |
| `ليمينفليكت_كوديكس_وفيريديس_كوديك_وفيريديس_كوديك` | `lemminflect.codecs.OverridesCodec.OverridesCodec` | دالة |
| `ليمينفليكت_كوديكس_وفيريديس_كوديك_وفيريديس_كوديك_إلى_نص` | `lemminflect.codecs.OverridesCodec.OverridesCodec.toString` | دالة |
| `ليمينفليكت_كوديكس_وفيريديس_كوديك_وفيريديس_كوديك_حمّل` | `lemminflect.codecs.OverridesCodec.OverridesCodec.load` | دالة |
| `ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينتري` | `lemminflect.codecs.InflTCorpFileCodec.Entry` | دالة |
| `ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينفل_T_كورب_ملف_كوديك` | `lemminflect.codecs.InflTCorpFileCodec.InflTCorpFileCodec` | دالة |
| `ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينفل_T_كورب_ملف_كوديك_إلى_نص` | `lemminflect.codecs.InflTCorpFileCodec.InflTCorpFileCodec.toString` | دالة |
| `ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينفل_T_كورب_ملف_كوديك_حمّل` | `lemminflect.codecs.InflTCorpFileCodec.InflTCorpFileCodec.load` | دالة |
| `ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينفل_T_كورب_ملف_كوديك_فروم_نص` | `lemminflect.codecs.InflTCorpFileCodec.InflTCorpFileCodec.fromString` | دالة |
| `ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك` | `lemminflect.codecs.InflectionLUCodec.InflectionLUCodec` | دالة |
| `ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك_إلى_نص` | `lemminflect.codecs.InflectionLUCodec.InflectionLUCodec.toString` | دالة |
| `ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك_حدّث_فور_اوكس_مود` | `lemminflect.codecs.InflectionLUCodec.InflectionLUCodec.updateForAuxMod` | دالة |
| `ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك_حمّل` | `lemminflect.codecs.InflectionLUCodec.InflectionLUCodec.load` | دالة |
| `ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك_فروم_نص` | `lemminflect.codecs.InflectionLUCodec.InflectionLUCodec.fromString` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_ابلي_كابس_ستيل` | `lemminflect.core.LexicalUtils.applyCapsStyle` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_ابلي_كابس_ستيل_إلى_قاموس` | `lemminflect.core.LexicalUtils.applyCapsStyleToDict` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_بين_تاج_التس` | `lemminflect.core.LexicalUtils.pennTagAlts` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_تاج_إلى_U_بوس` | `lemminflect.core.LexicalUtils.tagToUPos` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_جلب_كابس_ستيل` | `lemminflect.core.LexicalUtils.getCapsStyle` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_كات_اند_نوع_إلى_تاج` | `lemminflect.core.LexicalUtils.catAndTypeToTag` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_كاتيجوري_إلى_U_بوس` | `lemminflect.core.LexicalUtils.categoryToUPos` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_وبوس_إلى_تاجس` | `lemminflect.core.LexicalUtils.uposToTags` | دالة |
| `ليمينفليكت_كور_ليكسيكال_وتيلس_وبوس_إلى_كاتيجوري` | `lemminflect.core.LexicalUtils.uposToCategory` | دالة |
| `ليمينفليكت_كور_ليماتيزير_روليس_ليماتيزير_روليس` | `lemminflect.core.LemmatizerRules.LemmatizerRules` | دالة |
| `ليمينفليكت_كور_ليماتيزير_روليس_ليماتيزير_روليس_ليماتيز` | `lemminflect.core.LemmatizerRules.LemmatizerRules.lemmatize` | دالة |
| `ليمينفليكت_كور_ليماتيزير_ليماتيزير` | `lemminflect.core.Lemmatizer.Lemmatizer` | دالة |
| `ليمينفليكت_كور_ليماتيزير_ليماتيزير_جلب_كل_ليماس` | `lemminflect.core.Lemmatizer.Lemmatizer.getAllLemmas` | دالة |
| `ليمينفليكت_كور_ليماتيزير_ليماتيزير_جلب_كل_ليماس_OOV` | `lemminflect.core.Lemmatizer.Lemmatizer.getAllLemmasOOV` | دالة |
| `ليمينفليكت_كور_ليماتيزير_ليماتيزير_جلب_ليما` | `lemminflect.core.Lemmatizer.Lemmatizer.getLemma` | دالة |
| `ليمينفليكت_كور_ليماتيزير_ليماتيزير_سباسي_جلب_ليما` | `lemminflect.core.Lemmatizer.Lemmatizer.spacyGetLemma` | دالة |
| `ليمينفليكت_كور_ليماتيزير_ليماتيزير_هل_تاج_أساس_فورم` | `lemminflect.core.Lemmatizer.Lemmatizer.isTagBaseForm` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_مورفولوجي_ستيل_موديل` | `lemminflect.core.InflectionRules.MorphologyStyleModel` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_مورفولوجي_ستيل_موديل_جلب_ستيل` | `lemminflect.core.InflectionRules.MorphologyStyleModel.getStyle` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس` | `lemminflect.core.InflectionRules.InflectionRules` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_جريك_ناون` | `lemminflect.core.InflectionRules.InflectionRules.buildGrecNoun` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_داوبليد_ادج_ادف` | `lemminflect.core.InflectionRules.InflectionRules.buildDoubledAdjAdv` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_داوبليد_فيرب` | `lemminflect.core.InflectionRules.InflectionRules.buildDoubledVerb` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_ريج_ادج_ادف` | `lemminflect.core.InflectionRules.InflectionRules.buildRegAdjAdv` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_ريج_فيرب` | `lemminflect.core.InflectionRules.InflectionRules.buildRegVerb` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_ريج_ناون` | `lemminflect.core.InflectionRules.InflectionRules.buildRegNoun` | دالة |
| `ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_مورف` | `lemminflect.core.InflectionRules.InflectionRules.morph` | دالة |
| `ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس` | `lemminflect.core.Inflections.Inflections` | دالة |
| `ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_جلب_كل_ينفليكتيونس` | `lemminflect.core.Inflections.Inflections.getAllInflections` | دالة |
| `ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_جلب_كل_ينفليكتيونس_OOV` | `lemminflect.core.Inflections.Inflections.getAllInflectionsOOV` | دالة |
| `ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_جلب_ينفليكتيون` | `lemminflect.core.Inflections.Inflections.getInflection` | دالة |
| `ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_سباسي_جلب_ينفل` | `lemminflect.core.Inflections.Inflections.spacyGetInfl` | دالة |
| `ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_ضبط_وس_ينتيرنال_ليماتيزير` | `lemminflect.core.Inflections.Inflections.setUseInternalLemmatizer` | دالة |
| `ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_هل_وسينج_ينتيرنال_ليماتيزير` | `lemminflect.core.Inflections.Inflections.isUsingInternalLemmatizer` | دالة |
| `ليمينفليكت_هل_تاج_أساس_فورم` | `lemminflect.isTagBaseForm` | دالة |
| `ليمينفليكت_وتيلس_بروجريس_بار_بروجريس_بار` | `lemminflect.utils.ProgressBar.ProgressBar` | دالة |
| `ليمينفليكت_وتيلس_بروجريس_بار_بروجريس_بار_امسح` | `lemminflect.utils.ProgressBar.ProgressBar.clear` | دالة |
| `ليمينفليكت_وتيلس_بروجريس_بار_بروجريس_بار_حدّث` | `lemminflect.utils.ProgressBar.ProgressBar.update` | دالة |
| `ليمينفليكت_وتيلس_بيانات_كونتينير_بيانات_كونتينير` | `lemminflect.utils.DataContainer.DataContainer` | دالة |
| `ليمينفليكت_وتيلس_بيانات_كونتينير_بيانات_كونتينير_حمّل` | `lemminflect.utils.DataContainer.DataContainer.load` | دالة |
| `ليمينفليكت_وتيلس_بيانات_كونتينير_بيانات_كونتينير_ساف` | `lemminflect.utils.DataContainer.DataContainer.save` | دالة |
| `ليمينفليكت_وتيلس_سينجليتون_سينجليتون` | `lemminflect.utils.Singleton.Singleton` | دالة |
| `ليمينفليكت_وتيلس_كوربوس_وتيلس_حمّل_NLTK_كوربوس` | `lemminflect.utils.CorpusUtils.loadNLTKCorpus` | دالة |
| `ليمينفليكت_وتيلس_كوربوس_وتيلس_هل_ASCII_كلمة` | `lemminflect.utils.CorpusUtils.isASCIIWord` | دالة |
| `ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس` | `lemminflect.utils.Unigrams.Unigrams` | دالة |
| `ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_جلب_عدد` | `lemminflect.utils.Unigrams.Unigrams.getCount` | دالة |
| `ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_جلب_عدد_فور_ليما` | `lemminflect.utils.Unigrams.Unigrams.getCountForLemma` | دالة |
| `ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_جلب_عدد_فور_ينفليكتيونس` | `lemminflect.utils.Unigrams.Unigrams.getCountForInflections` | دالة |
| `ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_حمّل` | `lemminflect.utils.Unigrams.Unigrams.load` | دالة |
| `ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_ساف` | `lemminflect.utils.Unigrams.Unigrams.save` | دالة |
| `ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_ساف_كاونتير` | `lemminflect.utils.Unigrams.Unigrams.saveCounter` | دالة |
| `ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_كونفيرت_إلى_كلمة_مفتاح` | `lemminflect.utils.Unigrams.Unigrams.convertToWordKey` | دالة |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ADJ` | `lemminflect.slexicon.SKey.SKey.ADJ` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ADV` | `lemminflect.slexicon.SKey.SKey.ADV` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_AUX` | `lemminflect.slexicon.SKey.SKey.AUX` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_BROAD_NEG` | `lemminflect.slexicon.SKey.SKey.BROAD_NEG` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_COMPL` | `lemminflect.slexicon.SKey.SKey.COMPL` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_CONJ` | `lemminflect.slexicon.SKey.SKey.CONJ` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_DET` | `lemminflect.slexicon.SKey.SKey.DET` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_GLREG` | `lemminflect.slexicon.SKey.SKey.GLREG` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_INV` | `lemminflect.slexicon.SKey.SKey.INV` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_INV_بيريف` | `lemminflect.slexicon.SKey.SKey.INV_PERIPH` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_IRREG` | `lemminflect.slexicon.SKey.SKey.IRREG` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_LINK` | `lemminflect.slexicon.SKey.SKey.LINK` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_MODAL` | `lemminflect.slexicon.SKey.SKey.MODAL` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_MOD_TYPE` | `lemminflect.slexicon.SKey.SKey.MOD_TYPE` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_NOUN` | `lemminflect.slexicon.SKey.SKey.NOUN` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PAST` | `lemminflect.slexicon.SKey.SKey.PAST` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PAST_PART` | `lemminflect.slexicon.SKey.SKey.PAST_PART` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PLUR` | `lemminflect.slexicon.SKey.SKey.PLUR` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PREP` | `lemminflect.slexicon.SKey.SKey.PREP` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PRES_PART` | `lemminflect.slexicon.SKey.SKey.PRES_PART` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PRON` | `lemminflect.slexicon.SKey.SKey.PRON` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_REG` | `lemminflect.slexicon.SKey.SKey.REG` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_REGD` | `lemminflect.slexicon.SKey.SKey.REGD` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_SING` | `lemminflect.slexicon.SKey.SKey.SING` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_THIRD_PRES` | `lemminflect.slexicon.SKey.SKey.THIRD_PRES` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_TRAN` | `lemminflect.slexicon.SKey.SKey.TRAN` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_TYPE` | `lemminflect.slexicon.SKey.SKey.TYPE` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_VERB` | `lemminflect.slexicon.SKey.SKey.VERB` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بروبير` | `lemminflect.slexicon.SKey.SKey.PROPER` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بريسينت` | `lemminflect.slexicon.SKey.SKey.PRESENT` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بلورال` | `lemminflect.slexicon.SKey.SKey.PLURAL` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بوسيتيف` | `lemminflect.slexicon.SKey.SKey.POSITIVE` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بوسيتيون` | `lemminflect.slexicon.SKey.SKey.POSITION` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_جكاونت` | `lemminflect.slexicon.SKey.SKey.GCOUNT` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_جيندير` | `lemminflect.slexicon.SKey.SKey.GENDER` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ديتران` | `lemminflect.slexicon.SKey.SKey.DITRAN` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ديمونست` | `lemminflect.slexicon.SKey.SKey.DEMONST` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ستاتيف` | `lemminflect.slexicon.SKey.SKey.STATIVE` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_سوبيرلاتيف` | `lemminflect.slexicon.SKey.SKey.SUPERLATIVE` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_سينجولار` | `lemminflect.slexicon.SKey.SKey.SINGULAR` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_كبلكستران` | `lemminflect.slexicon.SKey.SKey.CPLXTRAN` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_كومباراتيف` | `lemminflect.slexicon.SKey.SKey.COMPARATIVE` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ميتاريج` | `lemminflect.slexicon.SKey.SKey.METAREG` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ونكاونت` | `lemminflect.slexicon.SKey.SKey.UNCOUNT` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ينتران` | `lemminflect.slexicon.SKey.SKey.INTRAN` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ينتير` | `lemminflect.slexicon.SKey.SKey.INTERR` | ثابت |
| `ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ينفيناتيف` | `lemminflect.slexicon.SKey.SKey.INFINATIVE` | ثابت |
| `ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات_MAX_ليتير_IDX` | `lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData.MAX_LETTER_IDX` | ثابت |
| `ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات_WVEC_LEN` | `lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData.WVEC_LEN` | ثابت |
| `ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات_MAX_ليتير_IDX` | `lemminflect.kmodels.ModelInflInData.ModelInflInData.MAX_LETTER_IDX` | ثابت |
| `ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات_WVEC_LEN` | `lemminflect.kmodels.ModelInflInData.ModelInflInData.WVEC_LEN` | ثابت |
