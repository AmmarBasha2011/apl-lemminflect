"""مولّد تلقائياً — مكتبة lemminflect لـ APL.

مكتبة lemminflect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lemminflect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LEMMINFLECT_FUNCS = {
    "ليمينفليكت_جلب_كل_ليماس": "lemminflect.getAllLemmas",
    "ليمينفليكت_جلب_كل_ليماس_OOV": "lemminflect.getAllLemmasOOV",
    "ليمينفليكت_جلب_كل_ينفليكتيونس": "lemminflect.getAllInflections",
    "ليمينفليكت_جلب_كل_ينفليكتيونس_OOV": "lemminflect.getAllInflectionsOOV",
    "ليمينفليكت_جلب_ليما": "lemminflect.getLemma",
    "ليمينفليكت_جلب_ينفليكتيون": "lemminflect.getInflection",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح": "lemminflect.slexicon.SKey.SKey",
    "ليمينفليكت_سليكسيكون_سبيسياليست_يكستراكتور_سبيسياليست_يكستراكتور": "lemminflect.slexicon.SPECIALISTExtractor.SPECIALISTExtractor",
    "ليمينفليكت_سليكسيكون_سبيسياليست_يكستراكتور_سبيسياليست_يكستراكتور_يكستراكت": "lemminflect.slexicon.SPECIALISTExtractor.SPECIALISTExtractor.extract",
    "ليمينفليكت_سليكسيكون_سبيسياليست_ينتري_اوكس_مود_فاريانت": "lemminflect.slexicon.SPECIALISTEntry.AuxModVariant",
    "ليمينفليكت_سليكسيكون_سبيسياليست_ينتري_سبيسياليست_ينتري": "lemminflect.slexicon.SPECIALISTEntry.SPECIALISTEntry",
    "ليمينفليكت_سليكسيكون_سبيسياليست_ينتري_سبيسياليست_ينتري_جلب_نص": "lemminflect.slexicon.SPECIALISTEntry.SPECIALISTEntry.getString",
    "ليمينفليكت_سليكسيكون_سبيسياليست_ينتري_ستاندارد_فاريانت": "lemminflect.slexicon.SPECIALISTEntry.StandardVariant",
    "ليمينفليكت_ضبط_وس_ينتيرنال_ليماتيزير": "lemminflect.setUseInternalLemmatizer",
    "ليمينفليكت_كموديلس_K_ينفير_K_ينفير": "lemminflect.kmodels.KInfer.KInfer",
    "ليمينفليكت_كموديلس_K_ينفير_K_ينفير_جلب_اوتبوت_ينوم": "lemminflect.kmodels.KInfer.KInfer.getOutputEnum",
    "ليمينفليكت_كموديلس_K_ينفير_K_ينفير_شغّل": "lemminflect.kmodels.KInfer.KInfer.run",
    "ليمينفليكت_كموديلس_K_ينفير_K_ينفير_ويث_كيراس": "lemminflect.kmodels.KInfer.KInferWithKeras",
    "ليمينفليكت_كموديلس_K_ينفير_K_ينفير_ويث_كيراس_شغّل": "lemminflect.kmodels.KInfer.KInferWithKeras.run",
    "ليمينفليكت_كموديلس_K_ينفير_K_ينفير_ويث_نومبي": "lemminflect.kmodels.KInfer.KInferWithNumpy",
    "ليمينفليكت_كموديلس_K_ينفير_K_ينفير_ويث_نومبي_شغّل": "lemminflect.kmodels.KInfer.KInferWithNumpy.run",
    "ليمينفليكت_كموديلس_K_ينفير_ابلي_اكتيفاتيون": "lemminflect.kmodels.KInfer.applyActivation",
    "ليمينفليكت_كموديلس_K_ينفير_جلب_K_ينفير_ينستانك": "lemminflect.kmodels.KInfer.getKInferInstance",
    "ليمينفليكت_كموديلس_K_ينفير_ريلو": "lemminflect.kmodels.KInfer.relu",
    "ليمينفليكت_كموديلس_K_ينفير_سطّح": "lemminflect.kmodels.KInfer.flatten",
    "ليمينفليكت_كموديلس_K_ينفير_سوفتماكس": "lemminflect.kmodels.KInfer.softmax",
    "ليمينفليكت_كموديلس_كيراس_موديل_حد_TF_ميم": "lemminflect.kmodels.KerasModel.limitTFMem",
    "ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل": "lemminflect.kmodels.KerasModel.KerasModel",
    "ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل_جلب_ينبوت_شاب": "lemminflect.kmodels.KerasModel.KerasModel.getInputShape",
    "ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل_حمّل": "lemminflect.kmodels.KerasModel.KerasModel.load",
    "ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل_ساف": "lemminflect.kmodels.KerasModel.KerasModel.save",
    "ليمينفليكت_كموديلس_كيراس_موديل_كيراس_موديل_شغّل": "lemminflect.kmodels.KerasModel.KerasModel.run",
    "ليمينفليكت_كموديلس_موديل_ليما_كلاسيس_موديل_ليما_كلاسيس": "lemminflect.kmodels.ModelLemmaClasses.ModelLemmaClasses",
    "ليمينفليكت_كموديلس_موديل_ليما_كلاسيس_موديل_ليما_كلاسيس_جلب_رول_فهرس": "lemminflect.kmodels.ModelLemmaClasses.ModelLemmaClasses.getRuleIndex",
    "ليمينفليكت_كموديلس_موديل_ليما_كلاسيس_موديل_ليما_كلاسيس_ساف_فروم_رول_توبليس": "lemminflect.kmodels.ModelLemmaClasses.ModelLemmaClasses.saveFromRuleTuples",
    "ليمينفليكت_كموديلس_موديل_ليما_كلاسيس_موديل_ليما_كلاسيس_كومبوت_سوفيكس_رول": "lemminflect.kmodels.ModelLemmaClasses.ModelLemmaClasses.computeSuffixRule",
    "ليمينفليكت_كموديلس_موديل_ليما_موديل_ليما": "lemminflect.kmodels.ModelLemma.ModelLemma",
    "ليمينفليكت_كموديلس_موديل_ليما_موديل_ليما_إنشاء": "lemminflect.kmodels.ModelLemma.ModelLemma.create",
    "ليمينفليكت_كموديلس_موديل_ليما_موديل_ليما_ترين": "lemminflect.kmodels.ModelLemma.ModelLemma.train",
    "ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات": "lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData",
    "ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات_جلب_ليتير_كلاسيس": "lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData.getLetterClasses",
    "ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات_كلمة_إلى_فيك": "lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData.wordToVec",
    "ليمينفليكت_كموديلس_موديل_ينفل_موديل_ينفل": "lemminflect.kmodels.ModelInfl.ModelInfl",
    "ليمينفليكت_كموديلس_موديل_ينفل_موديل_ينفل_إنشاء": "lemminflect.kmodels.ModelInfl.ModelInfl.create",
    "ليمينفليكت_كموديلس_موديل_ينفل_موديل_ينفل_ترين": "lemminflect.kmodels.ModelInfl.ModelInfl.train",
    "ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات": "lemminflect.kmodels.ModelInflInData.ModelInflInData",
    "ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات_جلب_ليتير_كلاسيس": "lemminflect.kmodels.ModelInflInData.ModelInflInData.getLetterClasses",
    "ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات_كلمة_إلى_فيك": "lemminflect.kmodels.ModelInflInData.ModelInflInData.wordToVec",
    "ليمينفليكت_كوديكس_فورمس_تابل_فورمس_تابل": "lemminflect.codecs.FormsTable.FormsTable",
    "ليمينفليكت_كوديكس_ليما_LU_كوديك_ليما_LU_كوديك": "lemminflect.codecs.LemmaLUCodec.LemmaLUCodec",
    "ليمينفليكت_كوديكس_ليما_LU_كوديك_ليما_LU_كوديك_إلى_نص": "lemminflect.codecs.LemmaLUCodec.LemmaLUCodec.toString",
    "ليمينفليكت_كوديكس_ليما_LU_كوديك_ليما_LU_كوديك_حمّل": "lemminflect.codecs.LemmaLUCodec.LemmaLUCodec.load",
    "ليمينفليكت_كوديكس_ليما_LU_كوديك_ليما_LU_كوديك_فروم_نص": "lemminflect.codecs.LemmaLUCodec.LemmaLUCodec.fromString",
    "ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ليما_T_كورب_ملف_كوديك": "lemminflect.codecs.LemmaTCorpFileCodec.LemmaTCorpFileCodec",
    "ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ليما_T_كورب_ملف_كوديك_إلى_نص": "lemminflect.codecs.LemmaTCorpFileCodec.LemmaTCorpFileCodec.toString",
    "ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ليما_T_كورب_ملف_كوديك_حمّل": "lemminflect.codecs.LemmaTCorpFileCodec.LemmaTCorpFileCodec.load",
    "ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ليما_T_كورب_ملف_كوديك_فروم_نص": "lemminflect.codecs.LemmaTCorpFileCodec.LemmaTCorpFileCodec.fromString",
    "ليمينفليكت_كوديكس_ليما_T_كورب_ملف_كوديك_ينتري": "lemminflect.codecs.LemmaTCorpFileCodec.Entry",
    "ليمينفليكت_كوديكس_وفيريديس_كوديك_وفيريديس_كوديك": "lemminflect.codecs.OverridesCodec.OverridesCodec",
    "ليمينفليكت_كوديكس_وفيريديس_كوديك_وفيريديس_كوديك_إلى_نص": "lemminflect.codecs.OverridesCodec.OverridesCodec.toString",
    "ليمينفليكت_كوديكس_وفيريديس_كوديك_وفيريديس_كوديك_حمّل": "lemminflect.codecs.OverridesCodec.OverridesCodec.load",
    "ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينتري": "lemminflect.codecs.InflTCorpFileCodec.Entry",
    "ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينفل_T_كورب_ملف_كوديك": "lemminflect.codecs.InflTCorpFileCodec.InflTCorpFileCodec",
    "ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينفل_T_كورب_ملف_كوديك_إلى_نص": "lemminflect.codecs.InflTCorpFileCodec.InflTCorpFileCodec.toString",
    "ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينفل_T_كورب_ملف_كوديك_حمّل": "lemminflect.codecs.InflTCorpFileCodec.InflTCorpFileCodec.load",
    "ليمينفليكت_كوديكس_ينفل_T_كورب_ملف_كوديك_ينفل_T_كورب_ملف_كوديك_فروم_نص": "lemminflect.codecs.InflTCorpFileCodec.InflTCorpFileCodec.fromString",
    "ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك": "lemminflect.codecs.InflectionLUCodec.InflectionLUCodec",
    "ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك_إلى_نص": "lemminflect.codecs.InflectionLUCodec.InflectionLUCodec.toString",
    "ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك_حدّث_فور_اوكس_مود": "lemminflect.codecs.InflectionLUCodec.InflectionLUCodec.updateForAuxMod",
    "ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك_حمّل": "lemminflect.codecs.InflectionLUCodec.InflectionLUCodec.load",
    "ليمينفليكت_كوديكس_ينفليكتيون_LU_كوديك_ينفليكتيون_LU_كوديك_فروم_نص": "lemminflect.codecs.InflectionLUCodec.InflectionLUCodec.fromString",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_ابلي_كابس_ستيل": "lemminflect.core.LexicalUtils.applyCapsStyle",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_ابلي_كابس_ستيل_إلى_قاموس": "lemminflect.core.LexicalUtils.applyCapsStyleToDict",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_بين_تاج_التس": "lemminflect.core.LexicalUtils.pennTagAlts",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_تاج_إلى_U_بوس": "lemminflect.core.LexicalUtils.tagToUPos",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_جلب_كابس_ستيل": "lemminflect.core.LexicalUtils.getCapsStyle",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_كات_اند_نوع_إلى_تاج": "lemminflect.core.LexicalUtils.catAndTypeToTag",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_كاتيجوري_إلى_U_بوس": "lemminflect.core.LexicalUtils.categoryToUPos",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_وبوس_إلى_تاجس": "lemminflect.core.LexicalUtils.uposToTags",
    "ليمينفليكت_كور_ليكسيكال_وتيلس_وبوس_إلى_كاتيجوري": "lemminflect.core.LexicalUtils.uposToCategory",
    "ليمينفليكت_كور_ليماتيزير_روليس_ليماتيزير_روليس": "lemminflect.core.LemmatizerRules.LemmatizerRules",
    "ليمينفليكت_كور_ليماتيزير_روليس_ليماتيزير_روليس_ليماتيز": "lemminflect.core.LemmatizerRules.LemmatizerRules.lemmatize",
    "ليمينفليكت_كور_ليماتيزير_ليماتيزير": "lemminflect.core.Lemmatizer.Lemmatizer",
    "ليمينفليكت_كور_ليماتيزير_ليماتيزير_جلب_كل_ليماس": "lemminflect.core.Lemmatizer.Lemmatizer.getAllLemmas",
    "ليمينفليكت_كور_ليماتيزير_ليماتيزير_جلب_كل_ليماس_OOV": "lemminflect.core.Lemmatizer.Lemmatizer.getAllLemmasOOV",
    "ليمينفليكت_كور_ليماتيزير_ليماتيزير_جلب_ليما": "lemminflect.core.Lemmatizer.Lemmatizer.getLemma",
    "ليمينفليكت_كور_ليماتيزير_ليماتيزير_سباسي_جلب_ليما": "lemminflect.core.Lemmatizer.Lemmatizer.spacyGetLemma",
    "ليمينفليكت_كور_ليماتيزير_ليماتيزير_هل_تاج_أساس_فورم": "lemminflect.core.Lemmatizer.Lemmatizer.isTagBaseForm",
    "ليمينفليكت_كور_ينفليكتيون_روليس_مورفولوجي_ستيل_موديل": "lemminflect.core.InflectionRules.MorphologyStyleModel",
    "ليمينفليكت_كور_ينفليكتيون_روليس_مورفولوجي_ستيل_موديل_جلب_ستيل": "lemminflect.core.InflectionRules.MorphologyStyleModel.getStyle",
    "ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس": "lemminflect.core.InflectionRules.InflectionRules",
    "ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_جريك_ناون": "lemminflect.core.InflectionRules.InflectionRules.buildGrecNoun",
    "ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_داوبليد_ادج_ادف": "lemminflect.core.InflectionRules.InflectionRules.buildDoubledAdjAdv",
    "ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_داوبليد_فيرب": "lemminflect.core.InflectionRules.InflectionRules.buildDoubledVerb",
    "ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_ريج_ادج_ادف": "lemminflect.core.InflectionRules.InflectionRules.buildRegAdjAdv",
    "ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_ريج_فيرب": "lemminflect.core.InflectionRules.InflectionRules.buildRegVerb",
    "ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_بويلد_ريج_ناون": "lemminflect.core.InflectionRules.InflectionRules.buildRegNoun",
    "ليمينفليكت_كور_ينفليكتيون_روليس_ينفليكتيون_روليس_مورف": "lemminflect.core.InflectionRules.InflectionRules.morph",
    "ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس": "lemminflect.core.Inflections.Inflections",
    "ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_جلب_كل_ينفليكتيونس": "lemminflect.core.Inflections.Inflections.getAllInflections",
    "ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_جلب_كل_ينفليكتيونس_OOV": "lemminflect.core.Inflections.Inflections.getAllInflectionsOOV",
    "ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_جلب_ينفليكتيون": "lemminflect.core.Inflections.Inflections.getInflection",
    "ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_سباسي_جلب_ينفل": "lemminflect.core.Inflections.Inflections.spacyGetInfl",
    "ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_ضبط_وس_ينتيرنال_ليماتيزير": "lemminflect.core.Inflections.Inflections.setUseInternalLemmatizer",
    "ليمينفليكت_كور_ينفليكتيونس_ينفليكتيونس_هل_وسينج_ينتيرنال_ليماتيزير": "lemminflect.core.Inflections.Inflections.isUsingInternalLemmatizer",
    "ليمينفليكت_هل_تاج_أساس_فورم": "lemminflect.isTagBaseForm",
    "ليمينفليكت_وتيلس_بروجريس_بار_بروجريس_بار": "lemminflect.utils.ProgressBar.ProgressBar",
    "ليمينفليكت_وتيلس_بروجريس_بار_بروجريس_بار_امسح": "lemminflect.utils.ProgressBar.ProgressBar.clear",
    "ليمينفليكت_وتيلس_بروجريس_بار_بروجريس_بار_حدّث": "lemminflect.utils.ProgressBar.ProgressBar.update",
    "ليمينفليكت_وتيلس_بيانات_كونتينير_بيانات_كونتينير": "lemminflect.utils.DataContainer.DataContainer",
    "ليمينفليكت_وتيلس_بيانات_كونتينير_بيانات_كونتينير_حمّل": "lemminflect.utils.DataContainer.DataContainer.load",
    "ليمينفليكت_وتيلس_بيانات_كونتينير_بيانات_كونتينير_ساف": "lemminflect.utils.DataContainer.DataContainer.save",
    "ليمينفليكت_وتيلس_سينجليتون_سينجليتون": "lemminflect.utils.Singleton.Singleton",
    "ليمينفليكت_وتيلس_كوربوس_وتيلس_حمّل_NLTK_كوربوس": "lemminflect.utils.CorpusUtils.loadNLTKCorpus",
    "ليمينفليكت_وتيلس_كوربوس_وتيلس_هل_ASCII_كلمة": "lemminflect.utils.CorpusUtils.isASCIIWord",
    "ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس": "lemminflect.utils.Unigrams.Unigrams",
    "ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_جلب_عدد": "lemminflect.utils.Unigrams.Unigrams.getCount",
    "ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_جلب_عدد_فور_ليما": "lemminflect.utils.Unigrams.Unigrams.getCountForLemma",
    "ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_جلب_عدد_فور_ينفليكتيونس": "lemminflect.utils.Unigrams.Unigrams.getCountForInflections",
    "ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_حمّل": "lemminflect.utils.Unigrams.Unigrams.load",
    "ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_ساف": "lemminflect.utils.Unigrams.Unigrams.save",
    "ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_ساف_كاونتير": "lemminflect.utils.Unigrams.Unigrams.saveCounter",
    "ليمينفليكت_وتيلس_ونيجرامس_ونيجرامس_كونفيرت_إلى_كلمة_مفتاح": "lemminflect.utils.Unigrams.Unigrams.convertToWordKey",
}

LEMMINFLECT_CONSTS = {
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ADJ": "lemminflect.slexicon.SKey.SKey.ADJ",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ADV": "lemminflect.slexicon.SKey.SKey.ADV",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_AUX": "lemminflect.slexicon.SKey.SKey.AUX",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_BROAD_NEG": "lemminflect.slexicon.SKey.SKey.BROAD_NEG",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_COMPL": "lemminflect.slexicon.SKey.SKey.COMPL",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_CONJ": "lemminflect.slexicon.SKey.SKey.CONJ",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_DET": "lemminflect.slexicon.SKey.SKey.DET",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_GLREG": "lemminflect.slexicon.SKey.SKey.GLREG",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_INV": "lemminflect.slexicon.SKey.SKey.INV",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_INV_بيريف": "lemminflect.slexicon.SKey.SKey.INV_PERIPH",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_IRREG": "lemminflect.slexicon.SKey.SKey.IRREG",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_LINK": "lemminflect.slexicon.SKey.SKey.LINK",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_MODAL": "lemminflect.slexicon.SKey.SKey.MODAL",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_MOD_TYPE": "lemminflect.slexicon.SKey.SKey.MOD_TYPE",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_NOUN": "lemminflect.slexicon.SKey.SKey.NOUN",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PAST": "lemminflect.slexicon.SKey.SKey.PAST",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PAST_PART": "lemminflect.slexicon.SKey.SKey.PAST_PART",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PLUR": "lemminflect.slexicon.SKey.SKey.PLUR",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PREP": "lemminflect.slexicon.SKey.SKey.PREP",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PRES_PART": "lemminflect.slexicon.SKey.SKey.PRES_PART",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_PRON": "lemminflect.slexicon.SKey.SKey.PRON",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_REG": "lemminflect.slexicon.SKey.SKey.REG",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_REGD": "lemminflect.slexicon.SKey.SKey.REGD",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_SING": "lemminflect.slexicon.SKey.SKey.SING",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_THIRD_PRES": "lemminflect.slexicon.SKey.SKey.THIRD_PRES",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_TRAN": "lemminflect.slexicon.SKey.SKey.TRAN",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_TYPE": "lemminflect.slexicon.SKey.SKey.TYPE",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_VERB": "lemminflect.slexicon.SKey.SKey.VERB",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بروبير": "lemminflect.slexicon.SKey.SKey.PROPER",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بريسينت": "lemminflect.slexicon.SKey.SKey.PRESENT",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بلورال": "lemminflect.slexicon.SKey.SKey.PLURAL",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بوسيتيف": "lemminflect.slexicon.SKey.SKey.POSITIVE",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_بوسيتيون": "lemminflect.slexicon.SKey.SKey.POSITION",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_جكاونت": "lemminflect.slexicon.SKey.SKey.GCOUNT",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_جيندير": "lemminflect.slexicon.SKey.SKey.GENDER",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ديتران": "lemminflect.slexicon.SKey.SKey.DITRAN",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ديمونست": "lemminflect.slexicon.SKey.SKey.DEMONST",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ستاتيف": "lemminflect.slexicon.SKey.SKey.STATIVE",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_سوبيرلاتيف": "lemminflect.slexicon.SKey.SKey.SUPERLATIVE",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_سينجولار": "lemminflect.slexicon.SKey.SKey.SINGULAR",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_كبلكستران": "lemminflect.slexicon.SKey.SKey.CPLXTRAN",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_كومباراتيف": "lemminflect.slexicon.SKey.SKey.COMPARATIVE",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ميتاريج": "lemminflect.slexicon.SKey.SKey.METAREG",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ونكاونت": "lemminflect.slexicon.SKey.SKey.UNCOUNT",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ينتران": "lemminflect.slexicon.SKey.SKey.INTRAN",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ينتير": "lemminflect.slexicon.SKey.SKey.INTERR",
    "ليمينفليكت_سليكسيكون_S_مفتاح_S_مفتاح_ينفيناتيف": "lemminflect.slexicon.SKey.SKey.INFINATIVE",
    "ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات_MAX_ليتير_IDX": "lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData.MAX_LETTER_IDX",
    "ليمينفليكت_كموديلس_موديل_ليما_ين_بيانات_موديل_ليما_ين_بيانات_WVEC_LEN": "lemminflect.kmodels.ModelLemmaInData.ModelLemmaInData.WVEC_LEN",
    "ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات_MAX_ليتير_IDX": "lemminflect.kmodels.ModelInflInData.ModelInflInData.MAX_LETTER_IDX",
    "ليمينفليكت_كموديلس_موديل_ينفل_ين_بيانات_موديل_ينفل_ين_بيانات_WVEC_LEN": "lemminflect.kmodels.ModelInflInData.ModelInflInData.WVEC_LEN",
}

IMPORT_MODULES = ['lemminflect', 'lemminflect.codecs.FormsTable', 'lemminflect.codecs.InflTCorpFileCodec', 'lemminflect.codecs.InflectionLUCodec', 'lemminflect.codecs.LemmaLUCodec', 'lemminflect.codecs.LemmaTCorpFileCodec', 'lemminflect.codecs.OverridesCodec', 'lemminflect.core.InflectionRules', 'lemminflect.core.Inflections', 'lemminflect.core.Lemmatizer', 'lemminflect.core.LemmatizerRules', 'lemminflect.core.LexicalUtils', 'lemminflect.kmodels.KInfer', 'lemminflect.kmodels.KerasModel', 'lemminflect.kmodels.ModelInfl', 'lemminflect.kmodels.ModelInflInData', 'lemminflect.kmodels.ModelLemma', 'lemminflect.kmodels.ModelLemmaClasses', 'lemminflect.kmodels.ModelLemmaInData', 'lemminflect.slexicon.SKey', 'lemminflect.slexicon.SPECIALISTEntry', 'lemminflect.slexicon.SPECIALISTExtractor', 'lemminflect.utils.CorpusUtils', 'lemminflect.utils.DataContainer', 'lemminflect.utils.ProgressBar', 'lemminflect.utils.Singleton', 'lemminflect.utils.Unigrams']
IMPORT_CHECK = r"(?<![\w.])(?:lemminflect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LEMMINFLECT_HELP = [
    "# lemminflect - مكتبة lemminflect للغة APL",
]

_LEMMINFLECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lemminflect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LEMMINFLECT_CONSTS:
        return LEMMINFLECT_CONSTS[word]
    if word in LEMMINFLECT_FUNCS:
        return LEMMINFLECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LEMMINFLECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LEMMINFLECT_TOKEN.sub(_lemminflect_replace, text)
