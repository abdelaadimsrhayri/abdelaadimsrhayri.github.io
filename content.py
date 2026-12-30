# -*- coding: utf-8 -*-
"""All the text of the website, in Arabic and English.

Edit this file, then run:  python build.py
Every text is a pair: ("Arabic", "English").
"""

# The address of the site once it is online, for example "https://example.com".
# It is used for search engines and link previews. Leave "" until it is known.
SITE_URL = "https://abdelaadimsrhayri.github.io"

EMAIL = "absrhayri@qu.edu.qa"
ORCID = "0000-0002-6983-2396"

NAME = ("عبد العظيم صغيري", "Abdelaadim Srhayri")
ROLE = (
    "أستاذ مشارك في العقيدة والفكر الإسلامي بجامعة قطر",
    "Associate Professor of Islamic Creed and Thought, Qatar University",
)
LEDE = (
    "تدور أبحاثه حول التأصيل القرآني للعقيدة، وتجديد درس علم الكلام، وعلم الجمال في القرآن الكريم، وتحقيق التراث العقدي المغربي.",
    "His research covers the Qur’anic grounding of creed, the renewal of teaching in kalām (Islamic theology), aesthetics in the Qur’an, and the editing of Moroccan theological manuscripts.",
)
STUDIO_ALT = (
    "عبد العظيم صغيري بالجلباب المغربي يتحدث، وإلى جانبه مخطوط مفتوح",
    "Abdelaadim Srhayri speaking in a Moroccan djellaba beside an open manuscript",
)
PORTRAIT_ALT = ("صورة شخصية لعبد العظيم صغيري", "Portrait of Abdelaadim Srhayri")

BIO = [
    (
        "ولد عبد العظيم صغيري بإقليم الراشدية بالمغرب، وحفظ القرآن الكريم برواية ورش عن نافع على يد والده الحاج محمد بن العربي صغيري، من علماء القرويين، وعلى يد عدد من الفقهاء.",
        "Abdelaadim Srhayri was born in the province of Errachidia, Morocco. He memorised the Qur’an in the transmission of Warsh from Nāfiʿ under his father, al-Ḥājj Muḥammad ibn al-ʿArabī Srhayri, a scholar of al-Qarawiyyin, and several other teachers.",
    ),
    (
        "بدأ مساره معلما بالتعليم الابتدائي سنة 1990، ثم عمل مشرفا ومفتشا تربويا، ثم أستاذا مكونا بالمركز الجهوي لمهن التربية ببني ملال. والتحق سنة 2010 بمؤسسة دار الحديث الحسنية بالرباط، ثم سنة 2018 بكلية الشريعة والدراسات الإسلامية بجامعة قطر.",
        "He began as a primary school teacher in 1990, became an educational supervisor and inspector, and then trained teachers at the Regional Centre for Education Professions in Beni Mellal. In 2010 he joined Dar El Hadith El Hassania in Rabat, and in 2018 the College of Sharia and Islamic Studies at Qatar University.",
    ),
    (
        "يحمل شهادتي دكتوراه: الأولى في العلوم الإسلامية بتحقيق مخطوط لأبي سالم العياشي في مسألة التكفير، والثانية في العلوم الإنسانية في جمالية التأثير القرآني. ومن هذين المدخلين، تحقيق التراث والنظر الجمالي، يتفرع كثير من أعماله.",
        "He holds two doctorates: one in Islamic sciences, for a critical edition of a manuscript by Abū Sālim al-ʿAyyāshī on the question of takfīr (declaring a Muslim an unbeliever), and one in the humanities, on the aesthetics of the Qur’an’s effect on its listeners. Much of his work grows from these two starting points.",
    ),
]

# ---------------------------------------------------------------- research areas
# key: (name, description)
AREAS = {
    "root": (
        ("التأصيل القرآني للعقيدة", "Grounding creed in the Qur’an"),
        (
            "كيف تستخلص الدروس العقدية من القرآن الكريم، وما منطلقات هذا التأصيل ومقاصده ومفاهيمه.",
            "How lessons of creed can be drawn from the Qur’an itself, and the premises, aims and concepts of that approach.",
        ),
    ),
    "kalam": (
        ("تجديد الدرس العقدي وعلم الكلام", "Renewing kalām and its teaching"),
        (
            "مناهج تدريس العقيدة في الجامعة، وقراءة النص العقدي، وصلة علم الكلام بالدلالة والترجمة.",
            "How creed is taught at university, how theological texts are read, and what kalām shares with semantics and translation.",
        ),
    ),
    "beauty": (
        ("علم الجمال في القرآن والسنة", "Aesthetics in the Qur’an and Sunna"),
        (
            "الرؤية القرآنية للجمال، والتأثير الجمالي للنص القرآني، والتصوير الفني في الحديث النبوي.",
            "The Qur’anic view of beauty, the aesthetic effect of the Qur’anic text, and artistic imagery in the Prophetic hadith.",
        ),
    ),
    "heritage": (
        ("التراث العقدي بالغرب الإسلامي", "Theological heritage of the Islamic West"),
        (
            "تحقيق نصوص مغربية ودراستها، ومنها موقف أبي سالم العياشي من التكفير والغلو والتطرف.",
            "Editing and studying Maghribi texts, among them Abū Sālim al-ʿAyyāshī’s stand against takfīr and extremism.",
        ),
    ),
    "other": (
        ("الفقه والحديث والفكر المعاصر", "Fiqh, hadith and contemporary thought"),
        ("", ""),
    ),
}

# ---------------------------------------------------------------- publications
# (year, area, title, details)
BOOKS = [
    ("2018", "other",
     ("الدليل المرجعي لتدريس مقرر «إحياء التربية الإسلامية»", "Reference Guide to Teaching the “Iḥyāʾ al-Tarbiya al-Islāmiyya” Textbook"),
     ("دار المعارف، المغرب", "Dār al-Maʿārif, Morocco")),
    ("2015", "heritage",
     ("الحكم بالعدل والإنصاف الرافع للخلاف في ما وقع بين بعض فقهاء سجلماسة من الخلاف", "A Just and Fair Ruling on the Dispute among Some Jurists of Sijilmasa"),
     ("لأبي سالم العياشي. دراسة وتحقيق. منشورات وزارة الأوقاف والشؤون الإسلامية، المغرب", "By Abū Sālim al-ʿAyyāshī. Critical edition and study. Ministry of Endowments and Islamic Affairs, Morocco")),
    ("2015", "kalam",
     ("تجديد الدرس العقدي وتطويره مضمونا ومنهجا", "Renewing and Developing the Teaching of Creed: Content and Method"),
     ("ضمن احتفالية الذكرى الخمسينية لتأسيس دار الحديث الحسنية", "Published for the fiftieth anniversary of Dar El Hadith El Hassania")),
    ("2015", "other",
     ("مؤسسة دار الحديث الحسنية: الرؤية والرسالة والمسار", "Dar El Hadith El Hassania: Vision, Mission and Path"),
     ("إشراف وتنسيق", "Editor")),
    ("2015", "other",
     ("مؤسسة المسجد بين التأميم والتحرير", "The Mosque as an Institution: Between Nationalisation and Liberation"),
     ("محرر مشارك. كتاب منار الهدى، رقم 3", "Associate editor. Manār al-Hudā Books, no. 3")),
    ("2014", "other",
     ("الدولة المدنية وإشكال الهوية", "The Civil State and the Question of Identity"),
     ("بالاشتراك. كتاب منار الهدى، رقم 2", "Co-author. Manār al-Hudā Books, no. 2")),
    ("2013", "other",
     ("الربيع العربي وأسئلة المرحلة", "The Arab Spring and the Questions of the Moment"),
     ("بالاشتراك. منشورات مجلة منار الهدى، رقم 1", "Co-author. Manār al-Hudā, no. 1")),
    ("2012", "beauty",
     ("علم الجمال: رؤية في التأسيس القرآني", "Aesthetics: A View of Its Qur’anic Foundations"),
     ("كتاب الأمة، العدد 151، قطر", "Kitāb al-Umma, no. 151, Qatar")),
    ("2012", "other",
     ("مركزية القرآن الكريم في نظرية المنهاج النبوي عند الأستاذ عبد السلام ياسين", "The Centrality of the Qur’an in Abdessalam Yassine’s Theory of the Prophetic Method"),
     ("إشراف وتنسيق. أعمال مؤتمر دولي، إسطنبول", "Editor. Proceedings of an international conference, Istanbul")),
    ("2009", "other",
     ("رجال صدقوا: سيرة العالم الرباني الشيخ الحاج محمد بن العربي صغيري", "Men Who Were True: The Life of Shaykh al-Ḥājj Muḥammad ibn al-ʿArabī Srhayri"),
     ("بالاشتراك", "Co-author")),
]

PAPERS = [
    ("2022", "other",
     ("التنمر العرقي بين ضوابط الشريعة الإسلامية ومبادئ التربية الحديثة", "Ethnic Bullying between Islamic Law Controls and the Principles of Modern Education"),
     ("بالاشتراك مع عبد العظيم صبري عبد العظيم. نشر بالإنجليزية في Journal of Positive School Psychology، المجلد 6، العدد 6، ص 5282–5291", "With Abdelazeem Sabry Abdelazeem. Journal of Positive School Psychology, vol. 6, no. 6, pp. 5282–5291")),
    ("2020", "kalam",
     ("الدرس العقدي بمؤسسة دار الحديث الحسنية: مداخل تطويره وآليات تجديده", "Teaching Creed at Dar El Hadith El Hassania: Ways to Develop and Renew It"),
     ("مركز البحث في العلوم الإسلامية والحضارة، الأغواط، الجزائر", "Research Centre in Islamic Sciences and Civilisation, Laghouat, Algeria")),
    ("2019", "root",
     ("في التأصيل القرآني للعقيدة (2): دراسة في المقاصد والغايات", "On Grounding Creed in the Qur’an (2): Aims and Purposes"),
     ("مجلة ذخائر، العدد 6، فاس", "Dhakhāʾir, no. 6, Fez")),
    ("2019", "root",
     ("في التأصيل القرآني للعقيدة (1): دراسة في دواعي الاشتغال ومسوغاته", "On Grounding Creed in the Qur’an (1): Motives and Justifications"),
     ("مجلة ذخائر، العدد 5، فاس", "Dhakhāʾir, no. 5, Fez")),
    ("2017", "kalam",
     ("الدرس العقدي وسبل تجديده: معالم ضابطة وصوى موجهة", "Teaching Creed and Ways to Renew It: Guiding Landmarks"),
     ("المدرسة العليا للأساتذة، جامعة سيدي محمد بن عبد الله، فاس", "École Normale Supérieure, Sidi Mohamed Ben Abdellah University, Fez")),
    ("2017", "other",
     ("أحاديث السلم المدني والسير", "Hadiths on Civil Peace and the Law of Nations"),
     ("مشروع «نحو جهد جماعي لبناء العمل الحديثي»، مكة المكرمة", "“Towards a Collective Effort in Hadith Work” project, Mecca")),
    ("2016", "kalam",
     ("علم الكلام وعلم الدلالة: سبل التجسير وآليات الاستمداد", "Kalām and Semantics: Building Bridges and Drawing on Both"),
     ("شعبة الدراسات الإسلامية، كلية الآداب ظهر المهراز، فاس", "Department of Islamic Studies, Faculty of Letters Dhar El Mahraz, Fez")),
    ("2016", "root",
     ("المقاصد العقدية في القرآن الكريم: قراءة في النسق المنهجي والمعرفي، تعقيب ونقد", "The Aims of Creed in the Qur’an: A Reading of Its Method and Theory of Knowledge, with a Critical Response"),
     ("مركز دراسات مقاصد الشريعة الإسلامية، مؤسسة الفرقان، لندن", "Centre for the Study of the Philosophy of Islamic Law, Al-Furqān Foundation, London")),
    ("2015", "beauty",
     ("خصائص الجمال: رؤية إسلامية", "The Characteristics of Beauty: An Islamic View"),
     ("المؤتمر الدولي الأول حول «الظاهرة الجمالية»، كلية الشريعة، قطر", "First International Conference on the Aesthetic Phenomenon, College of Sharia, Qatar")),
    ("2015", "root",
     ("التأصيل القرآني للعقيدة: دراسة في المنطلقات والمقاصد والمفاهيم", "Grounding Creed in the Qur’an: Premises, Aims and Concepts"),
     ("كلية الآداب ظهر المهراز، جامعة سيدي محمد بن عبد الله، فاس", "Faculty of Letters Dhar El Mahraz, Sidi Mohamed Ben Abdellah University, Fez")),
    ("2015", "root",
     ("التأسيس الإسلامي لعلم الأديان: التأصيل القرآني للعقيدة", "Islamic Foundations for the Study of Religions: Grounding Creed in the Qur’an"),
     ("جمعية البحوث والدراسات في الفكر الإسلامي ومقارنة الأديان، جامعة محمد الخامس، الرباط", "Association for Research in Islamic Thought and Comparative Religion, Mohammed V University, Rabat")),
    ("2015", "heritage",
     ("تعظيم قدر النبوة عند علماء سبتة، ودوره في تحقيق الأمن العقدي للأمة", "Reverence for Prophethood among the Scholars of Ceuta and Its Role in Safeguarding the Community’s Creed"),
     ("مؤسسة لسان الدين ابن الخطيب، فاس", "Lisān al-Dīn Ibn al-Khaṭīb Foundation, Fez")),
    ("2014", "heritage",
     ("ظاهرة التكفير في مغرب القرن الحادي عشر الهجري: قراءة في موقف أبي سالم العياشي من الغلو والتطرف", "Takfīr in Morocco in the Eleventh Century AH: Abū Sālim al-ʿAyyāshī on Excess and Extremism"),
     ("مجلة رواق المذهب المالكي، فاس", "Riwāq al-Madhhab al-Mālikī, Fez")),
    ("2014", "kalam",
     ("النص العقدي من إهمال التأويل إلى إعماله", "The Theological Text: From Neglecting Interpretation to Applying It"),
     ("الكلية متعددة الاختصاصات، الناظور", "Multidisciplinary Faculty, Nador")),
    ("2014", "root",
     ("نحو منهج مقترح لاستخلاص الدروس العقدية من القرآن الكريم", "Towards a Method for Drawing Lessons of Creed from the Qur’an"),
     ("مختبر تراث الغرب الإسلامي، كلية الآداب ظهر المهراز، فاس", "Heritage of the Islamic West Laboratory, Faculty of Letters Dhar El Mahraz, Fez")),
    ("2013", "kalam",
     ("الترجمة وعلم الكلام: قضايا وإشكالات", "Translation and Kalām: Issues and Problems"),
     ("مختبر الترجمة وتكامل المعارف، كلية الآداب والعلوم الإنسانية، مراكش", "Translation and Integration of Knowledge Laboratory, Faculty of Letters, Marrakesh")),
    ("2012", "kalam",
     ("مفهوم النص العقدي ومشروع أجرومية لقراءته والتعرف عليه", "The Concept of the Theological Text: Towards a Grammar for Reading It"),
     ("مؤسسة دار الحديث الحسنية، الرباط", "Dar El Hadith El Hassania, Rabat")),
    ("2012", "other",
     ("«الحرية أو الطوفان»: قراءة في كتاب حاكم المطيري", "“Freedom or the Flood”: A Reading of Hakim al-Mutairi’s Book"),
     ("كتاب منار الهدى، رقم 1", "Manār al-Hudā Books, no. 1")),
    ("2010", "heritage",
     ("ظاهرة التكفير وخصوصية الإصلاح العقدي في الغرب الإسلامي", "Takfīr and the Distinctive Character of Creedal Reform in the Islamic West"),
     ("مختبر مقاصد الوحي، كلية الآداب، بني ملال، والمعهد العالمي للفكر الإسلامي", "Maqāṣid al-Waḥy Laboratory, Faculty of Letters, Beni Mellal, and the International Institute of Islamic Thought")),
    ("2010", "beauty",
     ("جمالية التصوير الفني في الحديث النبوي الشريف: أرضية منهجية لدراسة الحديث النبوي جماليا", "The Aesthetics of Artistic Imagery in the Prophetic Hadith: A Methodological Basis"),
     ("مجموعة البحث في السنة والمعرفة، كلية الآداب والعلوم الإنسانية، بني ملال", "Research Group on Sunna and Knowledge, Faculty of Letters, Beni Mellal")),
    ("2008", "other",
     ("الشرط الجزائي في المعاملات البديلة وحكمه الشرعي", "Penalty Clauses in Alternative Finance and the Sharia Ruling on Them"),
     ("مجلة منار الهدى، العدد 12", "Manār al-Hudā, no. 12")),
    ("2008", "other",
     ("التمويلات البنكية الجديدة بالمغرب: رؤية شرعية", "New Forms of Bank Finance in Morocco: A Sharia View"),
     ("مجلة منار الهدى، العدد 11", "Manār al-Hudā, no. 11")),
    ("2008", "heritage",
     ("الكتاب المحكم المنتخب من عيون الحكم، لأحمد بن خلف الوراق", "Selections from the Finest Maxims, by Aḥmad ibn Khalaf al-Warrāq"),
     ("تقديم وتحقيق. مجلة منار الهدى، العدد 10", "Introduction and critical edition. Manār al-Hudā, no. 10")),
    ("2007", "other",
     ("علاقة الإحسان بالجهاد: قراءة في صلة التصوف بالجهاد", "Iḥsān and Jihad: On the Link between Sufism and Jihad"),
     ("مجلة منار الهدى، العدد 9", "Manār al-Hudā, no. 9")),
    ("2007", "other",
     ("الدولة المدنية في الفكر العلماني المعاصر: الإطار المرجعي والأسس النظرية", "The Civil State in Contemporary Secular Thought: Frame of Reference and Theory"),
     ("مجلة منار الهدى، العدد 8", "Manār al-Hudā, no. 8")),
    ("2005", "other",
     ("العلم في العهد النبوي: أصول وضوابط", "Knowledge in the Prophetic Era: Principles and Rules"),
     ("مجلة منار الهدى، العدد المزدوج 5 و6", "Manār al-Hudā, double issue 5–6")),
    ("2002", "other",
     ("العلمانية وتطبيق الشريعة الإسلامية: مسوغات الطرح وتنوع المقاربات", "Secularism and the Application of Sharia: Arguments and Approaches"),
     ("مجلة منار الهدى، العدد 1", "Manār al-Hudā, no. 1")),
]

# Links to documents: the Arabic title exactly as written above, then the address.
LINKS = {
    "التنمر العرقي بين ضوابط الشريعة الإسلامية ومبادئ التربية الحديثة":
        "https://hdl.handle.net/10576/33305",
    "في التأصيل القرآني للعقيدة (2): دراسة في المقاصد والغايات":
        "https://dakhaer.islamanar.com/quranic-rooting-of-the-doctrine-2-a-study-of-purposes-and-objectives-a-vision-in-renewing-and-developing-contemporary-lesson/",
    "في التأصيل القرآني للعقيدة (1): دراسة في دواعي الاشتغال ومسوغاته":
        "https://dakhaer.islamanar.com/in-the-quranic-rooting-of-the-faith/",
    # Kitāb al-Umma, on the site of Qatar's Ministry of Awqaf
    "علم الجمال: رؤية في التأسيس القرآني":
        "https://www.islamweb.net/ar/library/content/1651/4435/",
    # the journal's own site
    "الكتاب المحكم المنتخب من عيون الحكم، لأحمد بن خلف الوراق":
        "https://islamanar.com/%D8%A7%D9%84%D9%83%D8%AA%D8%A7%D8%A8-%D8%A7%D9%84%D9%80%D9%85%D9%8F%D8%AD%D9%83%D9%85-%D8%A7%D9%84%D9%85%D9%86%D8%AA%D8%AE%D8%A8-%D9%85%D9%86-%D8%B9%D9%8A%D9%88%D9%86-%D8%A7%D9%84%D8%AD%D9%83%D9%85/",
    # printed in the first issue as «اللائكيون وتطبيق الشريعة الإسلامية»
    "العلمانية وتطبيق الشريعة الإسلامية: مسوغات الطرح وتنوع المقاربات":
        "https://islamanar.com/%D8%A7%D9%84%D9%84%D8%A7%D8%A6%D9%83%D9%8A%D9%88%D9%86-%D9%88%D8%AA%D8%B7%D8%A8%D9%8A%D9%82-%D8%A7%D9%84%D8%B4%D8%B1%D9%8A%D8%B9%D8%A9-%D8%A7%D9%84%D8%A5%D8%B3%D9%84%D8%A7%D9%85%D9%8A%D8%A9/",
}

# Pages that present a work without giving its text, written the same way.
ABOUT_LINKS = {
    # al-Rābiṭa al-Muḥammadiyya lil-ʿUlamāʾ, Morocco
    "الحكم بالعدل والإنصاف الرافع للخلاف في ما وقع بين بعض فقهاء سجلماسة من الخلاف":
        "https://www.arrabita.ma/blog/%D9%83%D8%AA%D8%A7%D8%A8-%D8%A7%D9%84%D8%AD%D9%83%D9%85-%D8%A8%D8%A7%D9%84%D8%B9%D8%AF%D9%84-%D9%88%D8%A7%D9%84%D8%A5%D9%86%D8%B5%D8%A7%D9%81-%D8%A7%D9%84%D8%B1%D8%A7%D9%81%D8%B9-%D9%84%D9%84%D8%AE/",
}

# Works first published in English: the Arabic pages show the original title below.
ENGLISH_ORIGINALS = {
    "التنمر العرقي بين ضوابط الشريعة الإسلامية ومبادئ التربية الحديثة",
}

FORTHCOMING = [
    ("", "beauty",
     ("من أجل تلق جمالي راشد للنص القرآني", "Towards a Mature Aesthetic Reception of the Qur’anic Text"),
     ("سلسلة روافد، وزارة الأوقاف، الكويت", "Rawāfid series, Ministry of Awqaf, Kuwait")),
    ("", "beauty",
     ("الرؤية القرآنية للجمال: دراسة في المفهوم والوظائف والخصائص", "The Qur’anic View of Beauty: Concept, Functions and Characteristics"),
     ("مركز الدراسات القرآنية، الرباط", "Centre for Qur’anic Studies, Rabat")),
    ("", "beauty",
     ("جمالية التأثير القرآني: النظرية والمنهج", "The Aesthetics of the Qur’an’s Effect: Theory and Method"),
     ("المعهد العالمي للفكر الإسلامي، الأردن", "International Institute of Islamic Thought, Jordan")),
    ("", "kalam",
     ("المدخل لدراسة العقيدة والتوحيد", "An Introduction to the Study of Creed and Tawḥīd"),
     ("منشورات الجالية المغربية بالخارج", "Publications for the Moroccan community abroad")),
]

EDITIONS = [
    ("", "heritage",
     ("العقد الفريد في صحة إيمان ذوي التقليد", "The Peerless Necklace: On the Validity of the Faith of Those Who Follow by Imitation"),
     ("لأبي الإخلاص محمد حسن البختي الخلوتي", "By Abū al-Ikhlāṣ Muḥammad Ḥasan al-Bakhtī al-Khalwatī")),
    ("", "heritage",
     ("شرح عقيدة أم البراهين", "Commentary on the Creed Umm al-Barāhīn"),
     ("لأبي عبد الله محمد بن إبراهيم التلمساني", "By Abū ʿAbd Allāh Muḥammad ibn Ibrāhīm al-Tilimsānī")),
    ("", "heritage",
     ("المنهج اللاحب في الصحبة والصاحب", "The Clear Path on Companionship and the Companion"),
     ("للشيخ علي المرصفي", "By Shaykh ʿAlī al-Marṣafī")),
    ("", "heritage",
     ("نصرة الفقير في الرد على أبي الحسن الصغير", "In Defence of the Faqīr: A Reply to Abū al-Ḥasan al-Ṣaghīr"),
     ("لمحمد بن يوسف السنوسي الحسني", "By Muḥammad ibn Yūsuf al-Sanūsī al-Ḥasanī")),
    ("", "heritage",
     ("رسائل في التزكية والسلوك", "Epistles on Purification and Spiritual Conduct"),
     ("لمحمد العربي بن محمد الهاشمي الحسني", "By Muḥammad al-ʿArabī ibn Muḥammad al-Hāshimī al-Ḥasanī")),
    ("", "heritage",
     ("معونة المكتسب وبغية التاجر المحتسب", "An Aid to the Earner and the Conscientious Merchant"),
     ("نظم بيوع ابن جماعة التونسي، لأبي سالم العياشي", "Abū Sālim al-ʿAyyāshī’s versification of Ibn Jamāʿa al-Tūnisī’s work on sales")),
    ("", "heritage",
     ("إرشاد المنتسب إلى فهم معونة المكتسب", "A Guide to Understanding the Aid to the Earner"),
     ("شرح أبي سالم العياشي على منظومته", "Abū Sālim al-ʿAyyāshī’s commentary on his own poem")),
]

TEXTBOOKS = (
    "شارك في تأليف ثلاثة مقررات اعتمدتها وزارة التربية الوطنية بالمغرب سنتي 2016 و2017: «فضاء التربية الإسلامية»، و«إحياء التربية الإسلامية»، و«واحة التربية الإسلامية».",
    "He co-authored three Islamic education textbooks approved by Morocco’s Ministry of National Education in 2016 and 2017: Faḍāʾ al-Tarbiya al-Islāmiyya, Iḥyāʾ al-Tarbiya al-Islāmiyya and Wāḥat al-Tarbiya al-Islāmiyya.",
)

# Titles shown on the home page (matched by the Arabic title in BOOKS)
FEATURED = [
    ("علم الجمال: رؤية في التأسيس القرآني",
     ("كتاب يعرض رؤية قرآنية لأسس علم الجمال، صدر في سلسلة كتاب الأمة.",
      "A book setting out Qur’anic foundations for aesthetics, published in the Kitāb al-Umma series.")),
    ("الحكم بالعدل والإنصاف الرافع للخلاف في ما وقع بين بعض فقهاء سجلماسة من الخلاف",
     ("تحقيق كتاب العياشي في الخلاف حول تكفير من أقر بوحدانية الله وجهل بعض ما له من الأوصاف. وأصل هذا التحقيق أطروحته للدكتوراه.",
      "His edition of al-ʿAyyāshī’s work on whether one who affirms God’s oneness but is ignorant of some of His attributes may be declared an unbeliever. It began as his doctoral thesis.")),
    ("تجديد الدرس العقدي وتطويره مضمونا ومنهجا",
     ("تصور لتطوير تدريس العقيدة بكليات الشريعة والدراسات الإسلامية.",
      "A proposal for developing how creed is taught in faculties of Sharia and Islamic studies.")),
]

# ---------------------------------------------------------------- education
DEGREES = [
    ("2015", ("التأهيل الجامعي في العقيدة والفكر الإسلامي", "University habilitation in Islamic creed and thought"),
     ("دار الحديث الحسنية، جامعة القرويين، الرباط", "Dar El Hadith El Hassania, al-Qarawiyyin University, Rabat")),
    ("2010", ("دكتوراه في العلوم الإسلامية", "Doctorate in Islamic sciences"),
     ("دار الحديث الحسنية. مشرف جدا مع التوصية بالطبع", "Dar El Hadith El Hassania. Awarded with high distinction (mention très honorable) and recommended for publication")),
    ("", ("دكتوراه في العلوم الإنسانية", "Doctorate in the humanities"),
     ("جامعة القاضي عياض، مراكش. مشرف جدا مع تنويه خاص من لجنة المناقشة", "Cadi Ayyad University, Marrakesh. Awarded with high distinction (mention très honorable) and special commendation from the jury")),
    ("", ("دبلوم الدراسات الإسلامية العليا في علوم القرآن والحديث", "Diploma of higher Islamic studies in Qur’an and hadith"),
     ("دار الحديث الحسنية، الرباط", "Dar El Hadith El Hassania, Rabat")),
    ("1997", ("دبلوم الدراسات العليا المعمقة في فقه المعاملات المالية", "Postgraduate diploma in the fiqh of financial transactions"),
     ("كلية الشريعة، فاس", "Faculty of Sharia, Fez")),
    ("1995", ("الإجازة العليا في الشريعة", "Bachelor’s degree in Sharia"),
     ("كلية الشريعة، فاس", "Faculty of Sharia, Fez")),
    ("1990", ("دبلوم مركز تكوين المعلمين", "Teacher training diploma"),
     ("مركز ابن الخطيب، فاس", "Ibn al-Khatib Centre, Fez")),
]

IJAZAS = [
    ("إجازة في قراءة الإمام نافع من المقرئ الدكتور عبد العلي المسؤول", "Licence in the reading of Imam Nāfiʿ, from Dr Abdelali al-Masʾūl"),
    ("إجازتان، مشرقية ومغربية، في قراءة الإمام نافع من أبي زكرياء محمد صغيري", "Two licences in the reading of Imam Nāfiʿ, Eastern and Maghribi, from Abū Zakariyyāʾ Muḥammad Srhayri"),
    ("إجازة عامة في رواية كتب السنة من المحدث عبد الله التليدي", "General licence to transmit the books of the Sunna, from the hadith scholar ʿAbd Allāh al-Talīdī"),
    ("إجازة بأسانيد متعددة في الموطأ ومذهب الإمام مالك من أبي زكرياء محمد صغيري", "Licence, with several chains of transmission, in the Muwaṭṭaʾ and the school of Imam Mālik, from Abū Zakariyyāʾ Muḥammad Srhayri"),
]

LANGUAGES = (
    "العربية والفرنسية قراءة وكتابة ومحادثة، والإنجليزية قراءة وكتابة.",
    "Arabic and French (reading, writing, speaking) and English (reading, writing).",
)

# ---------------------------------------------------------------- teaching
POSTS = [
    (("منذ 2018", "Since 2018"), ("أستاذ مشارك في العقيدة والفكر الإسلامي", "Associate Professor of Islamic Creed and Thought"),
     ("قسم العقيدة والدعوة، كلية الشريعة والدراسات الإسلامية، جامعة قطر. تولى رئاسة اللجنة العلمية بالقسم وتنسيق مقرر الأخلاق.",
      "Department of Creed and Daʿwa, College of Sharia and Islamic Studies, Qatar University. Has chaired the department’s scientific committee and coordinated the Ethics course.")),
    (("2015–2018", "2015–2018"), ("أستاذ التعليم العالي مشارك", "Associate Professor"),
     ("دار الحديث الحسنية، جامعة القرويين، الرباط", "Dar El Hadith El Hassania, al-Qarawiyyin University, Rabat")),
    (("2010–2015", "2010–2015"), ("أستاذ التعليم العالي مساعد", "Assistant Professor"),
     ("دار الحديث الحسنية، جامعة القرويين، الرباط", "Dar El Hadith El Hassania, al-Qarawiyyin University, Rabat")),
    (("8 سنوات", "8 years"), ("أستاذ التشريع المدرسي والتوثيق التربوي وأخلاقيات المهنة", "Teacher trainer in school legislation and professional ethics"),
     ("المركز الجهوي لمهن التربية، بني ملال", "Regional Centre for Education Professions, Beni Mellal")),
    (("1999–2002", "1999–2002"), ("مشرف تربوي ومفتش", "Educational supervisor and inspector"), ("المغرب", "Morocco")),
    (("1990–1999", "1990–1999"), ("أستاذ التعليم الابتدائي", "Primary school teacher"), ("المغرب", "Morocco")),
]

COURSES = [
    ("العقيدة والتوحيد", "Creed and tawḥīd"),
    ("علم الكلام وعلم الكلام الجديد", "Kalām and the new kalām"),
    ("التأصيل القرآني للعقيدة", "Grounding creed in the Qur’an"),
    ("الإيمان وظاهرة التكفير", "Faith and the phenomenon of takfīr"),
    ("التكفير وضوابطه", "Takfīr and its limits"),
    ("التصوف والأخلاق", "Sufism and ethics"),
    ("المدخل لدراسة الفلسفة الإسلامية", "Introduction to Islamic philosophy"),
    ("الفكر الإسلامي والثقافة الإسلامية", "Islamic thought and culture"),
    ("الاختلاف المذهبي في تاريخ المسلمين", "Doctrinal disagreement in Muslim history"),
    ("الأحكام العقدية ومآلاتها في الفكر والعمل", "Rulings of creed and their consequences in thought and practice"),
    ("مناهج البحث وتحقيق المخطوطات", "Research methods and manuscript editing"),
]

VISITING = [
    (("منذ 2014", "Since 2014"), ("المعهد الأوربي للعلوم الإسلامية", "European Institute of Islamic Sciences"),
     ("أصول الدين والفقه الإسلامي. بروكسيل، وفروعه بفرنسا وألمانيا وهولندا وإيطاليا", "Foundations of religion and fiqh. Brussels, with branches in France, Germany, the Netherlands and Italy")),
    (("2017–2018", "2017–2018"), ("كلية الآداب والعلوم الإنسانية، المحمدية", "Faculty of Letters and Human Sciences, Mohammedia"),
     ("مناهج الاستدلال في العقيدة، لطلبة الماجستير", "Methods of argument in creed, for master’s students")),
    (("2016–2017", "2016–2017"), ("معهد تكوين المرشدين والمرشدات والأئمة، الرباط", "Institute for the Training of Imams and Religious Guides, Rabat"),
     ("العقيدة وأصول الدين، لأفواج من المغرب وفرنسا وتونس ونيجيريا وتشاد ومالي", "Creed and foundations of religion, for cohorts from Morocco, France, Tunisia, Nigeria, Chad and Mali")),
    (("2016–2017", "2016–2017"), ("معهد القراءات والدراسات القرآنية، الرباط", "Institute of Qur’anic Readings and Studies, Rabat"),
     ("الفرق والمذاهب العقدية في الإسلام", "Schools and sects of creed in Islam")),
    (("2015–2017", "2015–2017"), ("مركز تكوين المفتشين، الرباط", "Inspector Training Centre, Rabat"),
     ("التأصيل القرآني للعقيدة فهما وتنزيلا", "Grounding creed in the Qur’an, in understanding and practice")),
    (("2015 و2017", "2015, 2017"), ("المركز الإسلامي بشمال كنتاكي، الولايات المتحدة", "Islamic Centre of Northern Kentucky, United States"),
     ("فلورنس، كنتاكي", "Florence, Kentucky")),
    (("2013", "2013"), ("المركز الثقافي لجمعية «إحسان»، كندا", "Cultural Centre of the Ihsan Association, Canada"), ("مونتريال", "Montreal")),
]

CURRICULUM = [
    (("جامعة قطر", "Qatar University"),
     ("توصيف جديد لمقرر «مبادئ الفلسفة الإسلامية»، وتطوير مقرري «الأخلاق» و«الإيمان وظاهرة التكفير».", "A new course description for “Principles of Islamic Philosophy”, and development of the courses “Ethics” and “Faith and the Phenomenon of Takfīr”.")),
    (("دار الحديث الحسنية", "Dar El Hadith El Hassania"),
     ("منهاج مقرر «العقيدة والفكر الإسلامي» بسلك البكالوريوس (2012)، ومقرر «الأحكام العقدية ومآلاتها» بالماجستير (2017)، وتنسيق اتفاقية إيراسموس بلوس مع الجامعة الإسلامية بروتردام.", "The bachelor’s syllabus in creed and Islamic thought (2012), a master’s course on rulings of creed and their consequences (2017), and coordination of the Erasmus+ agreement with the Islamic University of Rotterdam.")),
    (("وزارة التربية الوطنية بالمغرب", "Ministry of National Education, Morocco"),
     ("عضو اللجنة المركزية لمراجعة منهاج التربية الإسلامية ومقررها (2016).", "Member of the central committee that reviewed the Islamic education curriculum (2016).")),
    (("الجامعة الإسلامية الدولية للعلوم بإسبانيا", "International Islamic University of Sciences, Spain"),
     ("المشاركة في وضع مشروع دكتوراه «الفكر الإسلامي الأورو-متوسطي».", "Contributed to the design of a doctoral programme in Euro-Mediterranean Islamic thought.")),
]

SUPERVISION = (
    "أشرف على رسائل الدكتوراه والماجستير والبكالوريوس وناقشها بدار الحديث الحسنية، وكلية الآداب بالرباط، وجامعة سيدي محمد بن عبد الله بفاس، وجامعة القاضي عياض بمراكش، وكلية الشريعة ببيروت، والجامعة الإسلامية الدولية للعلوم بإسبانيا.",
    "He has supervised and examined doctoral, master’s and bachelor’s theses at Dar El Hadith El Hassania, the Faculty of Letters in Rabat, Sidi Mohamed Ben Abdellah University in Fez, Cadi Ayyad University in Marrakesh, the Faculty of Sharia in Beirut, and the International Islamic University of Sciences in Spain.",
)

# ---------------------------------------------------------------- talks
TALKS = [
    ("2017", ("أحاديث السلم المدني: محاولة في التصنيف والترتيب", "Hadiths on Civil Peace: An Attempt at Classification"),
     ("جمعية الحديث الشريف وإحياء التراث، عمان", "Hadith and Heritage Revival Association, Amman")),
    ("2017", ("الدرس العقدي وسبل تجديده: أفكار للتأمل وأطاريح للتداول", "Teaching Creed and Ways to Renew It: Ideas and Theses for Discussion"),
     ("المؤتمر الدولي «البحث التربوي وتجديد المناهج التعليمية»، فاس", "International conference on educational research and curriculum renewal, Fez")),
    ("2017", ("تجليات الجلال والجمال في القرآن الكريم", "Majesty and Beauty in the Qur’an"),
     ("المعهد الوطني للإحصاء والاقتصاد التطبيقي، المغرب", "National Institute of Statistics and Applied Economics, Morocco")),
    ("2017", ("الدرس العقدي ودوره في إدماج المفاهيم الحاملة لقيم الوسطية والاعتدال", "How Teaching Creed Can Carry the Values of Moderation and Balance"),
     ("كلية الآداب والعلوم الإنسانية، تطوان", "Faculty of Letters and Human Sciences, Tetouan")),
    ("2017", ("أحاديث السلم والسير", "Hadiths on Peace and the Law of Nations"),
     ("ندوة «نحو جهد جماعي لبناء العمل الحديثي»، مكة المكرمة", "“Towards a Collective Effort in Hadith Work” symposium, Mecca")),
    ("2017", ("الوسطية والأمن: مقتضيات التحقيق وشروط التحقق", "Moderation and Security: Requirements and Conditions"),
     ("جامعة الإمام عبد الرحمن بن فيصل، السعودية", "Imam Abdulrahman Bin Faisal University, Saudi Arabia")),
    ("2016", ("علم الكلام وعلم الدلالة: سبل التجسير وآليات الاستمداد", "Kalām and Semantics: Building Bridges and Drawing on Both"),
     ("ندوة «التكامل بين العلوم الشرعية والعلوم الإنسانية»، فاس", "Symposium on integrating the Sharia sciences and the humanities, Fez")),
    ("2016", ("حماية الأمن الروحي والفكري للإنسان والمجتمع: مساراته، تجلياته، وآفاقه", "Protecting the Spiritual and Intellectual Security of People and Society"),
     ("على هامش مؤتمر الدوحة الثاني عشر لحوار الأديان، الدوحة", "Alongside the 12th Doha Interfaith Dialogue Conference, Doha")),
    ("2015", ("خصائص الجمال: رؤية إسلامية", "The Characteristics of Beauty: An Islamic View"),
     ("المؤتمر الدولي الأول حول «الظاهرة الجمالية»، كلية الشريعة، قطر", "First International Conference on the Aesthetic Phenomenon, College of Sharia, Qatar")),
    ("2015", ("التأصيل القرآني للعقيدة: دراسة في المنطلقات والمقاصد والمفاهيم", "Grounding Creed in the Qur’an: Premises, Aims and Concepts"),
     ("ندوة «النص الشرعي: أسس الفهم وآليات التنزيل»، كلية الآداب، فاس", "Symposium on understanding and applying the religious text, Faculty of Letters, Fez")),
    ("2015", ("تعظيم قدر النبوة عند علماء سبتة", "Reverence for Prophethood among the Scholars of Ceuta"),
     ("ندوة «المدرسة الصوفية السبتية»، شفشاون", "Symposium on the Sufi school of Ceuta, held in Chefchaouen")),
    ("2014", ("ظاهرة التكفير في مغرب القرن الحادي عشر الهجري", "Takfīr in Morocco in the Eleventh Century AH"),
     ("الندوة الدولية الأولى حول الزاوية العياشية وخزانتها التراثية، المغرب", "First international symposium on the ʿAyyāshiyya Zawiya and its library, Morocco")),
    ("2014", ("النص العقدي من إهمال التأويل إلى إعماله", "The Theological Text: From Neglecting Interpretation to Applying It"),
     ("ندوة «التأويل في التراث الإسلامي بين القدماء والمحدثين»، الناظور", "Symposium on interpretation in the Islamic heritage, Nador")),
    ("2014", ("نحو منهج مقترح لاستخلاص الدروس العقدية من القرآن الكريم", "Towards a Method for Drawing Lessons of Creed from the Qur’an"),
     ("ندوة «الاجتهاد والتجديد: إشكال التأصيل والتنزيل»، فاس", "Symposium on ijtihād and renewal, Fez")),
    ("2013", ("مقاصد الشريعة الإسلامية: أداة للفهم ودليل للاستبصار", "The Aims of Sharia: A Tool for Understanding and a Guide to Insight"),
     ("المحاضرة الختامية للمؤتمر السنوي للجامعة الإسلامية بروتردام، هولندا", "Closing lecture, annual conference of the Islamic University of Rotterdam, the Netherlands")),
    ("2013", ("فتاوى العقيدة ودورها في تحقيق الأمن العقدي للأمة", "Fatwas on Creed and Their Role in Safeguarding the Community’s Creed"),
     ("المؤتمر الدولي «الفتوى واستشراف المستقبل»، جامعة القصيم، السعودية", "International conference on fatwa and the future, Qassim University, Saudi Arabia")),
    ("2013", ("العقيدة الإسلامية بالغرب: سبل التفعيل وآليات التنزيل", "Islamic Creed in the West: Putting It into Practice"),
     ("دوسلدورف، ألمانيا", "Düsseldorf, Germany")),
    ("2013", ("التطرف وخلفياته العقدية: قراءة في الأسباب وسبل التجاوز", "Extremism and Its Doctrinal Background: Causes and Ways to Overcome It"),
     ("بروكسيل، بلجيكا", "Brussels, Belgium")),
    ("2010", ("جمالية التصوير الفني في الحديث النبوي الشريف", "The Aesthetics of Artistic Imagery in the Prophetic Hadith"),
     ("كلية الآداب، بني ملال", "Faculty of Letters, Beni Mellal")),
    ("2010", ("الفكر الوسطي في بناء الدعوة: أرضية للتأمل ودعوة للاستبصار", "Moderate Thought in Building Daʿwa"),
     ("الملتقى الدولي «الوسطية والشباب»، الجزائر", "International forum on moderation and youth, Algeria")),
]

WORKSHOPS = [
    (("2017–2018", "2017–2018"), ("أصول الدين من خلال كتاب «النور المبين في قواعد عقائد الدين»", "Foundations of religion, taught through the book al-Nūr al-Mubīn"),
     ("تكوين عن بُعد لطلبة المعهد الأوربي للعلوم الإسلامية", "Online course for students of the European Institute of Islamic Sciences")),
    (("2015", "2015"), ("الدورة التدريبية في تحقيق المخطوطات", "Training course in manuscript editing"),
     ("دار الحديث الحسنية بشراكة مع مؤسسة الفرقان، الرباط", "Dar El Hadith El Hassania with the Al-Furqān Foundation, Rabat")),
    (("2014", "2014"), ("المتون العقدية: العقيدة الطحاوية بشرح الغنيمي أنموذجا", "Classical creeds: al-Ṭaḥāwī’s creed with al-Ghunaymī’s commentary"),
     ("أنتويرب، بلجيكا", "Antwerp, Belgium")),
    (("2014", "2014"), ("السيرة النبوية وفقه الاقتداء والتأسي، في ثلاثين حلقة", "The Prophet’s life and the practice of following his example, in thirty sessions"),
     ("فلورنس، كنتاكي، الولايات المتحدة", "Florence, Kentucky, United States")),
    (("2013", "2013"), ("الفرق الإسلامية نشأة وتطورا", "Islamic schools and sects: origins and development"),
     ("المعهد الأوربي للعلوم الإسلامية، بروكسيل", "European Institute of Islamic Sciences, Brussels")),
]

REVIEW = [
    ("مجلة كلية الشريعة والدراسات الإسلامية، جامعة قطر", "Journal of the College of Sharia and Islamic Studies, Qatar University"),
    ("مجلة الواضحة، دار الحديث الحسنية، الرباط", "Al-Wāḍiḥa, Dar El Hadith El Hassania, Rabat"),
    ("مجلة ذخائر، مركز فاطمة الفهرية للأبحاث والدراسات، فاس", "Dhakhāʾir, Fatima al-Fihriya Centre for Research and Studies, Fez"),
    ("مجلة منار الهدى، المغرب", "Manār al-Hudā, Morocco"),
    ("مجلة سراج، لندن", "Sirāj, London"),
    ("وزارة الأوقاف والشؤون الإسلامية بالمغرب، مصلحة إحياء التراث الإسلامي", "Ministry of Endowments and Islamic Affairs, Morocco, Islamic heritage section"),
    ("جائزة قطر العالمية لحوار الحضارات", "Qatar International Award for Dialogue among Civilizations"),
]

MEMBERSHIPS = [
    ("خبير في موسوعة الاستغراب، كرسي الإيسيسكو بجامعة قطر", "Expert, Encyclopaedia of Occidentalism, ISESCO Chair at Qatar University"),
    ("عضو مجلس أمناء المركز الدولي للأبحاث التربوية والعلمية والأكاديمية، باريس", "Trustee, International Centre for Educational, Scientific and Academic Research, Paris"),
    ("عضو اللجنة الاستشارية لمركز تدبير الاختلاف للدراسات والأبحاث، فاس", "Advisory board member, Centre for Managing Disagreement, Fez"),
    ("عضو المعهد الأوربي للعلوم الإسلامية، بلجيكا", "Member, European Institute of Islamic Sciences, Belgium"),
    ("باحث بقسم المخطوطات العربية بالمكتبة الجامعية، ليدن", "Researcher, Arabic manuscripts, Leiden University Library"),
    ("عضو اللجنة العلمية لموسوعة السنن النبوية والآثار", "Scientific committee member, Encyclopaedia of Prophetic Traditions and Reports"),
]

# ---------------------------------------------------------------- videos
# To add an episode, copy a line inside "episodes":
#   (YouTube id, length, date, title, summary)
# The id is the part after youtu.be/ in the video's link. The summary may be None.
# "link" may be None. "numbered": False is for recordings that are not a series.
VIDEOS_LEDE = (
    "سلسلتان من الدروس المرئية، في تزكية النفس وفي العقيدة، ومحاضرات ولقاءات أخرى.",
    "Two series of recorded lessons, on purifying the soul and on creed, with other lectures and interviews. The videos are in Arabic.",
)

VIDEO_SERIES = [
    {
        "name": ("فقه التزكية: قواعد ضابطة وتوجيهات مسددة", "The Fiqh of Tazkiya: Governing Rules and Guidance"),
        "intro": (
            "مجالس في تزكية النفس، تنشرها قناة أنشطة المخبر البحثي بكلية الشريعة والدراسات الإسلامية بجامعة قطر.",
            "Sessions on purifying the soul (tazkiya), published by the research lab of the College of Sharia and Islamic Studies at Qatar University.",
        ),
        "link": ("https://www.youtube.com/playlist?list=PLYCPG_rsN0T8", ("السلسلة كاملة على يوتيوب", "Full series on YouTube")),
        "thumbnail": "sddefault",
        "episodes": [
            ("wonpWXkGg5o", "57:49", ("نوفمبر 2026", "November 2026"),
             ("شروط التزكية القرآنية (1)", "The Qur’anic Conditions of Tazkiya (1)"),
             ("مجلس تأسيسي في حقيقة التزكية وأصولها، ومكانة التوحيد في تجديد الإيمان، والاقتداء بالنبي ﷺ.",
              "An opening session on what tazkiya is and where it comes from, the place of God’s oneness in renewing faith, and following the Prophet’s example.")),
            ("VPnDXF0vUIo", "55:45", ("نوفمبر 2026", "November 2026"),
             ("شروط التزكية القرآنية (2)", "The Qur’anic Conditions of Tazkiya (2)"),
             ("تكامل ثلاثة شروط: التأسي بالنبي ﷺ، والصدق في طلب وجه الله، وكثرة الذكر، وما ينشأ من خلل إذا غاب أحدها.",
              "How three conditions work together: following the Prophet, sincerity towards God, and frequent remembrance of Him; and what goes wrong when one is missing.")),
            ("HunYxGVJ8mI", "44:27", ("نوفمبر 2026", "November 2026"),
             ("الذكر: زاد الطريق وميزانه", "Remembrance of God: Provision and Measure for the Path"),
             ("الأوراد اليومية غذاء للقلب، وضابطان لفقه التزكية: الشريعة حاكمة، والتمييز بين التزكية السنية والبدعية.",
              "Daily devotions as food for the heart, and two rules for tazkiya: the Sharia governs it, and practice rooted in the Sunna must be distinguished from innovation.")),
            ("CWaEuZJv55w", "42:51", ("ديسمبر 2026", "December 2026"),
             ("الصحبة", "Companionship"),
             ("ضرورة الصحبة في طريق التزكية، وصفات العلماء الربانيين، وأثر الرفقة الصالحة في إحياء القلب.",
              "Why the path needs good company, the qualities of godly scholars, and how righteous companions revive the heart.")),
            ("40dfZgloxXA", "47:34", ("ديسمبر 2026", "December 2026"),
             ("جناية المصطلحات", "The Harm Done by Terminology"),
             ("أثر التسميات في فهم فقه التزكية، وتطور مصطلحاته عبر التاريخ، والإنصاف في قضايا التصوف.",
              "How labels shape the understanding of tazkiya, how its terms changed through history, and fairness on questions of Sufism.")),
            ("CNvB_xDsnLo", "38:53", ("ديسمبر 2026", "December 2026"),
             ("جناية الاقتباسات", "The Harm Done by Quotation"),
             ("كيف تجتزأ أقوال العلماء من سياقها لخدمة مواقف مسبقة، وموقف ابن تيمية من التصوف نموذجا.",
              "How scholars’ words are cut from their context to serve preconceived positions, with Ibn Taymiyya’s view of Sufism as the example.")),
        ],
    },
    {
        "name": ("العقيدة البانية", "The Creed That Builds (al-ʿAqīda al-Bāniya)"),
        "intro": ("ثماني حلقات نشرها على قناته الشخصية سنة 2020.", "Eight episodes published on his own channel in 2020."),
        "link": ("https://www.youtube.com/@srhayriabdelaadim3233/videos", ("قناته على يوتيوب", "His YouTube channel")),
        "thumbnail": "hqdefault",
        "episodes": [
            ("K3rHuRI-6t4", "32:43", None, ("تقديم عام", "General Introduction"), None),
            ("3Sne6vbCjg0", "35:09", None, ("العقيدة البانية بين الماهية والمقصد", "Between Essence and Purpose"), None),
            ("aMSaiyrf0Jo", "36:09", None, ("العقيدة البانية: تعريف وتفكيك", "Defining and Unpacking the Term"), None),
            ("Uq-q1gMfI-U", "36:45", None, ("الأسماء والصفات: تنبيهات وضوابط", "The Divine Names and Attributes: Cautions and Rules"), None),
            ("S584dLMfgGg", "34:06", None, ("العقيدة البانية في مواجهة الإلحاد", "Facing Atheism"), None),
            ("p9JPljVU2XM", "42:49", None, ("البرهان الأخلاقي على وجود الله تعالى ووحدانيته", "The Moral Argument for God’s Existence and Oneness"), None),
            ("0XHjriUn89A", "1:02:25", None, ("العقيدة البانية وتعظيم قدر النبوة", "Reverence for Prophethood"), None),
            ("S0ZjnfPha-Y", "1:14:59", None, ("الإيمان بالغيب في زمان تغول المادة وتأليه العقل", "Belief in the Unseen in an Age of Materialism and Deified Reason"), None),
        ],
    },
    {
        "name": ("محاضرات ولقاءات", "Lectures and interviews"),
        "intro": ("تسجيلات متفرقة، من الأحدث إلى الأقدم.", "Individual recordings, newest first."),
        "link": None,
        "thumbnail": "sddefault",
        "numbered": False,
        "episodes": [
            ("8Zd5JxS8ZuY", "1:18:28", ("سبتمبر 2023", "September 2023"),
             ("الكوارث الطبيعية وفق الرؤية الإسلامية: نظرات ووقفات", "Natural Disasters in the Islamic View: Reflections"),
             ("لقاء ضمن «أيام الله» على قناة الجزيرة مباشر.",
              "An interview for Ayyām Allāh (“Days of God”) on Al Jazeera Mubasher.")),
            ("g1s1Xyl9QOE", "1:25:03", ("مارس 2021", "March 2021"),
             ("مع النفس (2)", "With the Self (2)"),
             ("محاضرة عن بُعد في معرفة النفس ومداخلها ومخارجها، وهي السابعة والأخيرة في سلسلة «ما لا يسع المسلم جهله» التي نظمها نادي كلية الشريعة بجامعة قطر.",
              "An online lecture on knowing the self and what shapes it, the seventh and last in “What Every Muslim Should Know”, a series by several lecturers organised by the Sharia College Club at Qatar University.")),
        ],
    },
]
