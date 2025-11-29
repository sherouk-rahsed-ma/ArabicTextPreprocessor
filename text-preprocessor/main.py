from strategies.concrete.lemmatizers.farasa_lemmatizer import FarasaLemmatizer
from strategies.concrete.stemmers.farasa_stemmer import FarasaStemmer
from strategies.concrete.stemmers.light_stemmer import LightStemmer
from strategies.concrete.stopwords_handlers.stopwords_handler import StopwordsHandler
from strategies.preprocessor import Preprocessor as StrategyPreprocessor

def main():
    print("🚀 Customized NLP Pipeline Step By Step")

    text, labels = create_sample_data()
    text = ' '.join(text)

    preprocessor = StrategyPreprocessor(None, LightStemmer(), StopwordsHandler(remove_stopwords=True))
    preprocessed_text = preprocessor.execute(text)
    print("Results 1:")
    print(f"  Processed Text:    {preprocessed_text}")

    preprocessor = StrategyPreprocessor(FarasaLemmatizer(), None, StopwordsHandler(remove_stopwords=True))
    preprocessed_text = preprocessor.execute(text)
    print("Results 2:")
    print(f"  Processed Text:    {preprocessed_text}")

    print("\n✅ All experiments completed!")

def create_sample_data():
    texts = [
        # Positive reviews - آراء إيجابية مع تشويش
        "أحب هذا الفيلم movie إنه رائع 123.",
        "التصوير السينمائي جميل والموسيقى amazing رائعة 45.",
        "ممثلون موهوبون وقصة مشَوّقة.",
        "فيلم ممتاز excellent يستحق المشاهدة 789.",
        "مذهل رائع awesome لا يصدق 100%",
        "أداء performance رائع وإخراج متميّز",

        # Negative reviews - آراء سلبية مع تشويش
        "هذا الفيلم isn't سيئاً وممل فحسب bad 000",
        "سيء للغاية terrible ومضيعة للوقت waste 555",
        "ممل boring ومتوقع predictable ومزعج annoying",
        "أسوأ worst فيلم شاهدته في حياتي 999",
        "فظيع awful سيء bad مزعج 777",
        "سوء poor التمثيل والإخراج weak ضعيف",

        # Mixed/Neutral - آراء متوسطة مع تشويش
        "الفيلم acceptable مقبول لكنه ليس استثنائياً special 321",
        "بعض some المشاهد جيدة good والبعض الآخر عادي average 654",
        "قصة simple بسيطة ولكن الأداء good جيد 888",
        "ليس not سيئاً وليس not رائعاً 222",

        # Specific aspects - جوانب محددة مع تشويش
        "المؤثرات البصرية visual effects مذهلة لكن الحوار weak ضعيف 111",
        "الإضاءة lighting والتصوير جميلة beautiful لكن القصة predictable متوقعة 444",
        "الموسيقى التصويرية soundtrack رائعة والتمثيل acceptable مقبول 666",
        "الإخراج direction مبتكر لكن السيناريو script يحتاج تحسين improvement 333",

        # Emotional expressions - تعبيرات عاطفية مع تشويش
        "شعرت felt بالسعادة happiness throughout الفيلم 159",
        "لم أتوقع expect أن يكون be بهذا الجمال beauty 753",
        "أشعر feel بخيبة أمل disappointment كبيرة big 951",
        "كان was تجربة experience رائعة لا تنسى unforgettable 357",

        # Cultural context - سياق ثقافي مع تشويش
        "الفيلم يعبر express عن التراث heritage العربي بشكل جميل 246",
        "الحوار dialogue باللغة العربية الفصحى classical رائع 802",
        "الفيلم يقدم presents صورة image مشرفة للسينما cinema العربية 468",
        "أحب love طريقة طريقة عرض الثقافة culture المحلية local 135",

        # Technical aspects - جوانب تقنية مع تشويش
        "المونتاج editing سلس smooth والحركة movement سريعة fast 790",
        "الألوان colors والتصميم الجرافيكي graphic design ممتاز excellent 246",
        "الصوت sound واضح clear والمؤثرات effects واقعية realistic 813",
        "الإضاءة lighting مناسبة suitable للمشاهد scenes الدرامية dramatic 579",

        # Story and plot - القصة والحبكة مع تشويش
        "الحبكة plot مشَوّقة والنهاية ending غير متوقعة unexpected 680",
        "تطور development الشخصيات characters منطقي logical ومتقن professional 924",
        "الفيلم يحمل carries رسالة message إنسانية humanistic عميقة deep 731",
        "الحوار dialogue ذكي smart والحبكة plot متماسكة coherent 495",

        # Recommendation - توصيات مع تشويش
        "أنصح recommend الجميع everyone بمشاهدته watching 862",
        "لا أنصح not recommend بمشاهدته watching فهو مضيعة waste للوقت time 417",
        "مناسب suitable لمشاهدة watching العائلة family 293",
        "يصلح suitable للعرض screening في المناسبات occasions الثقافية cultural 648",

        # Additional noisy samples - عينات إضافية مشوشة
        "the الفيلم movie كان was جيد good ولكن but طويل long جداً too 505",
        "أحببت loved المشاهد scenes في in الصحراء desert 707",
        "التَصْوِيْرُ رائِعٌ والإِنْتاج production متميز 808",
        "الْفِيلْمُ يَسْتَحِقُّ deserves الْمُشَاهَدَةَ watching 909",
        "مُمِلٌّ boring وَغَيْرُ مُسَلٍّ not entertaining 101",
        "الْأَدَاءُ performance جَيِّدٌ good وَالْقِصَّةُ story مُمْتِعَةٌ enjoyable 202",
        "123 456 789 أرقام numbers في in النص text 303",
        "special_characters @#$% هنا here 404"
    ]
    labels = [1, 0, 1, 0, 1, 0]  # 1=positive, 0=negative
    return texts, labels
