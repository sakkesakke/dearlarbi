"""English and Arabic versions of the Dear Larbi guides.

Same structure, facts and sources as the NL/FR articles in articles_content.py.
Rule for this project: every guide exists in all four site languages (EN, NL, FR, AR).
Each language block may carry "seo_title" / "seo_desc" (~60 / ~155 characters) for search snippets.
"""

HELP_EN_AR = {
    "en": "<p>Need someone to talk to? In Belgium you can call the free <strong>Dementia Line of Alzheimer Liga Vlaanderen: <a href=\"tel:080088100\">0800&nbsp;88&nbsp;100</a></strong> (Dutch) or the <strong>Ligue Alzheimer: <a href=\"tel:080015225\">0800&nbsp;15&nbsp;225</a></strong> (French). In the Dear Larbi app you will find helplines for more than 80 countries. In an emergency: <a href=\"tel:112\">112</a>.</p>",
    "ar": "<p>هل تحتاج إلى من يستمع إليك؟ في بلجيكا يمكنك الاتصال مجانًا بـ<strong>خط الخرف التابع لـ Alzheimer Liga Vlaanderen: <a href=\"tel:080088100\"><bdi>0800&nbsp;88&nbsp;100</bdi></a></strong> (بالهولندية) أو بـ<strong>Ligue Alzheimer: <a href=\"tel:080015225\"><bdi>0800&nbsp;15&nbsp;225</bdi></a></strong> (بالفرنسية). وفي تطبيق Dear Larbi تجد خطوط المساعدة لأكثر من 80 بلدًا. في حالة الطوارئ: <a href=\"tel:112\"><bdi>112</bdi></a>.</p>",
}

EN_AR = {
    # ------------------------------------------------------------------ 1
    "hallucinations": {
        "en": {
            "slug": "lewy-body-dementia-hallucinations",
            "title": "Hallucinations in Lewy body dementia: what can you do?",
            "short": "Hallucinations in Lewy body dementia",
            "desc": "Does your loved one see people or animals that are not there? Why hallucinations are so common in Lewy body dementia, how to respond calmly and when to call the doctor.",
            "seo_title": "Hallucinations in Lewy body dementia | Dear Larbi",
            "seo_desc": "Does your loved one see people or animals that are not there? Why this is common in Lewy body dementia, how to respond calmly and when to call the doctor.",
            "lead": "Your father says children are playing in the room. Your mother sees a dog under the table. To them it is real. Here is how to respond calmly and safely.",
            "quick": [
                "Stay calm and don't argue: to your loved one, what they see is real.",
                "Acknowledge the feeling and reassure: \"I can't see it, but I'm here with you.\"",
                "Check the lighting, shadows, mirrors and glasses.",
                "Tell the doctor, especially if it is new or suddenly gets worse.",
                "Never start, stop or change a medicine yourself.",
            ],
            "body": """
<h2>Why is this so common?</h2>
<p>In Lewy body dementia, the parts of the brain that help us make sense of what we see are affected. As a result, about 7 in 10 people with this form of dementia will at some point have vivid, detailed hallucinations: often people, children or animals. They happen more often in the late afternoon, in the evening and at night.</p>
<p>Not everything is a hallucination. Sometimes a person <em>misinterprets</em> something: a coat on a hook looks like a person, a pattern in the carpet seems to move. Sometimes they believe a familiar person has been replaced by an impostor. That is also part of the illness.</p>

<h2>How do you respond in the moment?</h2>
<ol>
<li><strong>Stay calm.</strong> Speak softly and slowly. Your calm is reassuring.</li>
<li><strong>Don't argue.</strong> Saying it isn't real rarely helps. Acknowledge the feeling instead: \"I can't see it, but I understand that it frightens you.\"</li>
<li><strong>Not bothered by it? Then nothing needs to happen.</strong> Some people don't mind their hallucinations, or even find them pleasant company.</li>
<li><strong>Offer a distraction</strong>: go to another room together, put on familiar music, offer a drink.</li>
<li><strong>Use gentle touch</strong> if you know your loved one likes it: a hand on the arm can bring a sense of safety.</li>
</ol>

<h2>What can you change at home?</h2>
<ul>
<li><strong>Good lighting</strong>, especially at dusk. Turn the lights on before it gets dark and close the curtains.</li>
<li><strong>Fewer shadows and reflections</strong>: cover a mirror or put away a shiny object if it causes fear.</li>
<li><strong>Calm surfaces</strong>: busy patterns on wallpaper, carpets or curtains can seem to \"move\".</li>
<li><strong>Have glasses and hearing aids checked</strong>: poorer sight or hearing makes mistakes more likely.</li>
</ul>

<h2>What about medicines?</h2>
<p>Tell the doctor what you see: when, how often, and whether it causes fear. The doctor can check whether a medicine is making the hallucinations worse. Medicines for movement problems (such as levodopa) can sometimes do this. Certain dementia medicines (cholinesterase inhibitors, such as donepezil or rivastigmine) also help some people with hallucinations.</p>
<p><strong>Important:</strong> medicines for psychosis (antipsychotics) can cause very severe side effects in Lewy body dementia. Read <a href=\"lewy-body-dementia-medication.html\">our article on medicines in Lewy body dementia</a>.</p>
""",
            "doctor": "<p>Call the GP <strong>the same day</strong> if hallucinations start <strong>suddenly</strong> or suddenly get worse, especially together with more confusion, drowsiness, fever or drinking less. This can be a sign of <strong>delirium</strong> (sudden confusion caused by, for example, an infection, dehydration, constipation, pain or a medicine). That is urgent. In danger: call <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>In Dear Larbi, <strong>\"What now?\"</strong> takes you step by step through what to do about hallucinations. With the <strong>Diary</strong> you note in a few taps when it happens, so you can give the doctor a clear picture. And the <strong>medical alert card</strong> warns care workers about dangerous antipsychotics in Lewy body dementia.</p>",
        },
        "ar": {
            "slug": "lewy-body-dementia-hallucinations",
            "title": "الهلوسة في الخرف بأجسام ليوي: ماذا تفعل؟",
            "short": "الهلوسة في الخرف بأجسام ليوي",
            "desc": "هل يرى قريبك أشخاصًا أو حيوانات غير موجودة؟ لماذا تكثر الهلوسة في الخرف بأجسام ليوي، وكيف تتصرف بهدوء، ومتى تتصل بالطبيب.",
            "seo_title": "الهلوسة في الخرف بأجسام ليوي | Dear Larbi",
            "seo_desc": "هل يرى قريبك أشخاصًا أو حيوانات غير موجودة؟ لماذا تكثر الهلوسة في الخرف بأجسام ليوي، وكيف تتصرف بهدوء، ومتى تتصل بالطبيب.",
            "lead": "يقول والدك إن أطفالًا يلعبون في الغرفة. وترى والدتك كلبًا تحت الطاولة. بالنسبة لهما، هذا حقيقي. إليك كيف تتعامل مع ذلك بهدوء وأمان.",
            "quick": [
                "حافظ على هدوئك ولا تجادل: ما يراه قريبك حقيقي بالنسبة له.",
                "اعترف بمشاعره وطمئنه: «لا أرى ذلك، لكنني معك».",
                "انتبه إلى الإضاءة والظلال والمرايا والنظارات.",
                "أخبر الطبيب، خاصة إذا كان الأمر جديدًا أو ازداد سوءًا فجأة.",
                "لا تبدأ دواءً ولا توقفه ولا تغيّره بنفسك أبدًا.",
            ],
            "body": """
<h2>لماذا يحدث هذا كثيرًا؟</h2>
<p>في الخرف بأجسام ليوي تتضرر أجزاء الدماغ التي تساعدنا على فهم ما نراه. لذلك فإن نحو 7 من كل 10 أشخاص مصابين بهذا النوع من الخرف تظهر لديهم في وقت ما هلوسات بصرية حيّة ومفصّلة: غالبًا أشخاص أو أطفال أو حيوانات. وتحدث أكثر في آخر العصر وفي المساء والليل.</p>
<p>ليس كل شيء هلوسة. أحيانًا <em>يخطئ</em> الشخص في تفسير ما يراه: معطف معلّق يبدو كأنه شخص، أو نقش على السجادة يبدو كأنه يتحرك. وأحيانًا يعتقد أن شخصًا مألوفًا قد استُبدل بمحتال. وهذا أيضًا جزء من المرض.</p>

<h2>كيف تتصرف في اللحظة نفسها؟</h2>
<ol>
<li><strong>حافظ على هدوئك.</strong> تكلّم بصوت منخفض وببطء. هدوؤك يبعث على الطمأنينة.</li>
<li><strong>لا تجادل.</strong> قول إن الأمر غير حقيقي نادرًا ما يفيد. اعترف بالشعور بدلًا من ذلك: «لا أرى ذلك، لكنني أفهم أنك خائف».</li>
<li><strong>لا يزعجه الأمر؟ إذن لا داعي لفعل شيء.</strong> بعض الناس لا تضايقهم هلوساتهم، بل يجدونها أحيانًا رفقة لطيفة.</li>
<li><strong>اشغله بشيء آخر</strong>: انتقلا معًا إلى غرفة أخرى، شغّل موسيقى مألوفة، قدّم له شيئًا ليشربه.</li>
<li><strong>المس بلطف</strong> إذا كنت تعرف أن قريبك يحب ذلك: يد على الذراع قد تمنحه شعورًا بالأمان.</li>
</ol>

<h2>ماذا يمكنك أن تغيّر في البيت؟</h2>
<ul>
<li><strong>إضاءة جيدة</strong>، خاصة عند الغروب. أشعل الأضواء قبل أن يحلّ الظلام وأغلق الستائر.</li>
<li><strong>ظلال وانعكاسات أقل</strong>: غطِّ المرآة أو أبعد الشيء اللامع إذا كان يسبب الخوف.</li>
<li><strong>أسطح هادئة</strong>: النقوش المزدحمة على ورق الجدران أو السجاد أو الستائر قد تبدو كأنها «تتحرك».</li>
<li><strong>افحص النظارات والسماعة</strong>: ضعف النظر أو السمع يجعل الأخطاء أكثر احتمالًا.</li>
</ul>

<h2>وماذا عن الأدوية؟</h2>
<p>صف للطبيب ما تراه: متى يحدث، وكم مرة، وهل يسبب الخوف. يستطيع الطبيب أن يتحقق مما إذا كان دواء ما يزيد الهلوسة سوءًا. فأدوية اضطرابات الحركة (مثل ليفودوبا) قد تفعل ذلك أحيانًا. كما أن بعض أدوية الخرف (مثبطات الكولينستراز مثل دونيبيزيل أو ريفاستيغمين) تساعد بعض المرضى على تخفيف الهلوسة أيضًا.</p>
<p><strong>مهم:</strong> الأدوية المضادة للذهان قد تسبب آثارًا جانبية شديدة جدًا في الخرف بأجسام ليوي. اقرأ <a href=\"lewy-body-dementia-medication.html\">مقالنا عن الأدوية في الخرف بأجسام ليوي</a>.</p>
""",
            "doctor": "<p>اتصل بطبيب الأسرة <strong>في اليوم نفسه</strong> إذا بدأت الهلوسة <strong>فجأة</strong> أو ازدادت سوءًا فجأة، خاصة مع زيادة الارتباك أو النعاس أو الحمى أو قلة الشرب. فقد يكون ذلك علامة على <strong>الهذيان</strong> (ارتباك مفاجئ سببه مثلًا عدوى أو جفاف أو إمساك أو ألم أو دواء). وهذا أمر عاجل. عند الخطر: اتصل بـ<a href=\"tel:112\"><bdi>112</bdi></a>.</p>",
            "app": "<p>في Dear Larbi يرشدك قسم <strong>«ماذا أفعل؟»</strong> خطوة بخطوة إلى ما تفعله عند الهلوسة. وفي <strong>اليوميات</strong> تسجّل ببضع لمسات متى يحدث ذلك، فتعطي الطبيب صورة واضحة. أما <strong>بطاقة التنبيه الطبية</strong> فتحذّر مقدّمي الرعاية من مضادات الذهان الخطرة في الخرف بأجسام ليوي.</p>",
        },
    },
    # ------------------------------------------------------------------ 2
    "medicines": {
        "en": {
            "slug": "lewy-body-dementia-medication",
            "title": "Lewy body dementia and medicines: why antipsychotics can be dangerous",
            "short": "Medicines in Lewy body dementia",
            "desc": "People with Lewy body dementia can react severely to antipsychotics such as haloperidol. What families need to know, what to watch for and how to protect your loved one, also in hospital.",
            "seo_title": "Lewy body dementia and antipsychotics | Dear Larbi",
            "seo_desc": "Antipsychotics such as haloperidol can cause severe reactions in Lewy body dementia. What families need to know and how to protect your loved one.",
            "lead": "This may be the most important thing a family needs to know about Lewy body dementia. It can make a hospital stay safer.",
            "quick": [
                "People with Lewy body dementia (and Parkinson's disease dementia) can react very severely to antipsychotics.",
                "Tell every doctor, pharmacy, emergency department and hospital: \"This is Lewy body dementia.\"",
                "Carry a card with the diagnosis and the medicines.",
                "Sudden stiffness, drowsiness or more confusion after a new medicine? Call the doctor straight away.",
                "Never stop or change a medicine yourself: discuss everything with the doctor.",
            ],
            "body": """
<h2>What are antipsychotics?</h2>
<p>Antipsychotics are medicines for psychosis, hallucinations or severe agitation. You may know haloperidol, but there are many. In people with dementia they are sometimes prescribed for hallucinations, suspicion or aggression.</p>

<h2>Why are they so risky in Lewy body dementia?</h2>
<p>The UK guideline (NICE) warns that in Lewy body dementia and Parkinson's disease dementia, antipsychotics can worsen movement problems and sometimes cause a <strong>severe sensitivity reaction</strong>. According to the Lewy Body Society, about half of people with Lewy body dementia react badly to these medicines.</p>
<p>More generally, antipsychotics are not harmless in dementia: they don't help everyone, and in people with dementia they raise the risk of stroke and death. That is why guidelines advise using them only in exceptional situations, at the lowest dose, for as short a time as possible, and reviewing regularly whether they are still needed.</p>

<h2>Why hospital can be a risk</h2>
<p>In an emergency department or on a ward, someone who is confused or agitated is sometimes quickly given a sedative. Staff don't always know it is Lewy body dementia. So:</p>
<ul>
<li>Say it <strong>at every contact</strong> and ask for it to be recorded in the notes.</li>
<li>Carry an <strong>alert card</strong> with the diagnosis, the medicines and the doctor's name.</li>
<li>For every new sedative, ask: <em>\"Is this safe in Lewy body dementia?\"</em></li>
</ul>

<h2>What to watch for after a new medicine</h2>
<p>Call the doctor straight away, or <a href=\"tel:112\">112</a> in danger, if after a new medicine your loved one suddenly:</p>
<ul>
<li>becomes much stiffer, walks much worse or falls more often;</li>
<li>becomes much drowsier or, on the contrary, much more confused;</li>
<li>has more trouble swallowing, gets a fever or seems very ill.</li>
</ul>

<h2>What can the doctor do instead?</h2>
<ul>
<li><strong>First look for a cause</strong>: pain, an infection, constipation, dehydration or delirium can trigger hallucinations and agitation.</li>
<li><strong>An approach without medicines</strong>: calm, light, a steady routine, reassurance (see <a href=\"lewy-body-dementia-hallucinations.html\">hallucinations</a> and <a href=\"dementia-agitation-aggression.html\">agitation</a>).</li>
<li><strong>Dementia medicines</strong> (cholinesterase inhibitors such as donepezil or rivastigmine) also help some people with hallucinations.</li>
<li>If an antipsychotic still seems necessary: let a specialist who knows Lewy body dementia decide, with close follow-up.</li>
</ul>
<p>Also ask the pharmacist to review all medicines together, including over-the-counter sleep or allergy remedies.</p>
""",
            "doctor": "<p>Do you notice <strong>sudden stiffness, drowsiness, confusion, swallowing problems or fever</strong> after a new medicine? Call the doctor <strong>straight away</strong>. In danger: <a href=\"tel:112\">112</a>. Bring the list of medicines.</p>",
            "app": "<p>Choose \"Lewy body dementia\" in Dear Larbi and the <strong>medical alert card</strong> automatically shows a clear warning about antipsychotics, together with the diagnosis, medicines and contacts, with a QR code. In <strong>Medication</strong> the whole family keeps the same list, so you can show it to every doctor.</p>",
        },
        "ar": {
            "slug": "lewy-body-dementia-medication",
            "title": "الخرف بأجسام ليوي والأدوية: لماذا قد تكون مضادات الذهان خطيرة",
            "short": "الأدوية في الخرف بأجسام ليوي",
            "desc": "قد يتفاعل المصابون بالخرف بأجسام ليوي بشدة مع مضادات الذهان مثل هالوبيريدول. ما يجب أن تعرفه العائلة، وما الذي تراقبه، وكيف تحمي قريبك، حتى في المستشفى.",
            "seo_title": "الخرف بأجسام ليوي ومضادات الذهان | Dear Larbi",
            "seo_desc": "قد تسبب مضادات الذهان مثل هالوبيريدول تفاعلات شديدة في الخرف بأجسام ليوي. ما يجب أن تعرفه العائلة وكيف تحمي قريبك، حتى في المستشفى.",
            "lead": "ربما يكون هذا أهم ما يجب أن تعرفه العائلة عن الخرف بأجسام ليوي. فقد يجعل الإقامة في المستشفى أكثر أمانًا.",
            "quick": [
                "قد يتفاعل المصابون بالخرف بأجسام ليوي (وبخرف باركنسون) بشدة كبيرة مع مضادات الذهان.",
                "قل لكل طبيب وصيدلية وقسم طوارئ ومستشفى: «الأمر يتعلق بالخرف بأجسام ليوي».",
                "احمل معك بطاقة فيها التشخيص والأدوية.",
                "تيبّس أو نعاس أو ارتباك مفاجئ بعد دواء جديد؟ اتصل بالطبيب فورًا.",
                "لا توقف دواءً ولا تغيّره بنفسك أبدًا: ناقش كل شيء مع الطبيب.",
            ],
            "body": """
<h2>ما هي مضادات الذهان؟</h2>
<p>مضادات الذهان أدوية تُستعمل للذهان أو الهلوسة أو الهياج الشديد. ربما تعرف منها هالوبيريدول، لكنها كثيرة. ولدى المصابين بالخرف تُوصف أحيانًا للهلوسة أو الشك أو العدوانية.</p>

<h2>لماذا هي خطيرة إلى هذا الحد في الخرف بأجسام ليوي؟</h2>
<p>تحذّر الإرشادات البريطانية (NICE) من أن مضادات الذهان في الخرف بأجسام ليوي وخرف باركنسون قد تزيد اضطرابات الحركة سوءًا، وقد تسبب أحيانًا <strong>تفاعل حساسية شديدًا</strong>. ووفقًا لجمعية Lewy Body Society فإن نحو نصف المصابين بالخرف بأجسام ليوي يتفاعلون بشكل سيئ مع هذه الأدوية.</p>
<p>وبشكل عام، ليست مضادات الذهان أدوية بريئة في حالات الخرف: فهي لا تفيد الجميع، وترفع لدى المصابين بالخرف خطر السكتة الدماغية والوفاة. لذلك تنصح الإرشادات باستعمالها في حالات استثنائية فقط، بأقل جرعة، ولأقصر مدة ممكنة، مع مراجعة منتظمة لمدى الحاجة إليها.</p>

<h2>لماذا قد يكون المستشفى مصدر خطر</h2>
<p>في قسم الطوارئ أو في المستشفى، قد يُعطى الشخص المرتبك أو المضطرب مهدّئًا بسرعة. ولا يعرف الطاقم دائمًا أن الأمر يتعلق بالخرف بأجسام ليوي. لذلك:</p>
<ul>
<li>قل ذلك <strong>في كل لقاء</strong>، واطلب أن يُسجَّل في الملف.</li>
<li>احمل <strong>بطاقة تنبيه</strong> فيها التشخيص والأدوية واسم الطبيب.</li>
<li>اسأل عند كل مهدّئ جديد: <em>«هل هذا آمن في الخرف بأجسام ليوي؟»</em></li>
</ul>

<h2>ما الذي تراقبه بعد دواء جديد؟</h2>
<p>اتصل بالطبيب فورًا، أو بـ<a href=\"tel:112\"><bdi>112</bdi></a> عند الخطر، إذا أصبح قريبك فجأة بعد دواء جديد:</p>
<ul>
<li>أكثر تيبّسًا بكثير، أو صار يمشي أسوأ بكثير، أو يسقط أكثر؛</li>
<li>أكثر نعاسًا بكثير، أو على العكس أكثر ارتباكًا بكثير؛</li>
<li>يبلع بصعوبة أكبر، أو أصيب بالحمى، أو يبدو مريضًا جدًا.</li>
</ul>

<h2>ماذا يستطيع الطبيب أن يفعل بدلًا من ذلك؟</h2>
<ul>
<li><strong>البحث أولًا عن السبب</strong>: الألم أو العدوى أو الإمساك أو الجفاف أو الهذيان قد تثير الهلوسة والهياج.</li>
<li><strong>أسلوب دون أدوية</strong>: الهدوء، والضوء، وروتين ثابت، والطمأنة (انظر <a href=\"lewy-body-dementia-hallucinations.html\">الهلوسة</a> و<a href=\"dementia-agitation-aggression.html\">الهياج</a>).</li>
<li><strong>أدوية الخرف</strong> (مثبطات الكولينستراز مثل دونيبيزيل أو ريفاستيغمين) تساعد بعض المرضى على تخفيف الهلوسة أيضًا.</li>
<li>إذا بدا مضاد الذهان ضروريًا رغم ذلك: يجب أن يقرّر ذلك طبيب مختص يعرف الخرف بأجسام ليوي، مع متابعة دقيقة.</li>
</ul>
<p>واطلب من الصيدلي أيضًا أن يراجع كل الأدوية معًا، بما فيها أدوية النوم أو الحساسية التي تُباع دون وصفة.</p>
""",
            "doctor": "<p>هل لاحظت بعد دواء جديد <strong>تيبّسًا أو نعاسًا أو ارتباكًا مفاجئًا، أو صعوبة في البلع، أو حمى</strong>؟ اتصل بالطبيب <strong>فورًا</strong>. عند الخطر: <a href=\"tel:112\"><bdi>112</bdi></a>. وخذ معك قائمة الأدوية.</p>",
            "app": "<p>اختر «الخرف بأجسام ليوي» في Dear Larbi، فتعرض <strong>بطاقة التنبيه الطبية</strong> تلقائيًا تحذيرًا واضحًا من مضادات الذهان، مع التشخيص والأدوية وأرقام الاتصال ورمز QR. وفي قسم <strong>الأدوية</strong> تحتفظ العائلة كلها بالقائمة نفسها، فتستطيع أن تعرضها على كل طبيب.</p>",
        },
    },
    # ------------------------------------------------------------------ 3
    "agitation": {
        "en": {
            "slug": "dementia-agitation-aggression",
            "title": "Agitation and aggression in dementia: look for the cause first",
            "short": "Agitation and aggression in dementia",
            "desc": "Is your loved one with dementia suddenly restless, angry or aggressive? Often pain, an infection, noise or boredom is behind it. How to find the cause, what helps in the moment and when to call the doctor.",
            "seo_title": "Agitation and aggression in dementia | Dear Larbi",
            "seo_desc": "Suddenly restless, angry or aggressive? Pain, an infection, noise or boredom is often behind it. How to find the cause and what helps in the moment.",
            "lead": "Agitation is often a message. Someone who can no longer say they are in pain, thirsty or unwell will show it in another way.",
            "quick": [
                "Look for the cause first: pain, infection, constipation, thirst, tiredness, noise, boredom.",
                "Sudden change in behaviour? Call the GP the same day: it may be delirium.",
                "Stay calm, speak briefly and quietly, and don't argue.",
                "Note when it happens: that is how you find patterns.",
                "Medicines only once causes have been checked, and with extra care in Lewy body dementia.",
            ],
            "body": """
<h2>Why does someone with dementia become agitated?</h2>
<p>A person with dementia is not being difficult on purpose. Restlessness, shouting, pacing or aggression almost always have a reason, even if it isn't visible straight away. Care guidelines therefore advise <strong>looking for causes first</strong> before starting any treatment. Common causes:</p>
<ul>
<li><strong>The body</strong>: pain, an infection (for example of the bladder), constipation, hunger or thirst, tiredness or poor sleep, side effects of medicines.</li>
<li><strong>The senses</strong>: poor sight or hearing, hallucinations.</li>
<li><strong>The surroundings</strong>: too much noise or too many people, too hot or too cold, an unfamiliar place.</li>
<li><strong>Feelings and contact</strong>: fear, boredom, not feeling understood, a task that is too difficult, feeling rushed.</li>
</ul>

<h2>Recognising delirium</h2>
<p><strong>Delirium</strong> is sudden, severe confusion. It is common in people with dementia but hard to spot because it looks like dementia. Watch out if someone changes <strong>within hours or days</strong>: much more confused, less attentive, restless or, on the contrary, very drowsy, hallucinations, sleeping or eating differently. Possible causes are an infection, dehydration, constipation, pain or a medicine. Delirium needs a doctor <strong>the same day</strong>.</p>

<h2>What helps in the moment?</h2>
<ol>
<li><strong>Stay calm yourself</strong>: speak softly, use short sentences, don't argue or correct.</li>
<li><strong>Give space</strong>: don't stand too close, let the person walk for a while if possible.</li>
<li><strong>Acknowledge the feeling</strong>: \"You're angry, I can see that. I'm here.\"</li>
<li><strong>Reduce stimulation</strong>: TV or radio off, fewer people in the room.</li>
<li><strong>Offer something familiar</strong>: music from their youth, something to drink, a calm walk.</li>
<li><strong>Keep everyone safe</strong>: put dangerous objects away, and step away yourself if you feel unsafe.</li>
</ol>

<h2>Preventing agitation</h2>
<ul>
<li><strong>Look for patterns</strong>: does it always happen at the same time, during washing, when there are visitors?</li>
<li><strong>A steady daily routine</strong> that alternates rest and activity.</li>
<li><strong>Daylight and movement</strong> during the day help with better sleep at night.</li>
<li><strong>Less coffee</strong> and other caffeine, especially in the afternoon.</li>
<li><strong>Activities that fit</strong>: something the person can still do and enjoys brings calm.</li>
</ul>

<h2>What about medicines?</h2>
<p>Only once causes such as pain, infection and the surroundings have been checked can a doctor consider calming medicines. Antipsychotics in dementia are only for exceptional situations, and are extra risky in Lewy body dementia or Parkinson's disease dementia. Read <a href=\"lewy-body-dementia-medication.html\">our article on medicines in Lewy body dementia</a>.</p>
<p>And don't forget yourself. Agitation and aggression are hard to live with. It is not meant personally, and asking for help is a strength, not a weakness.</p>
""",
            "doctor": "<p>Call the GP <strong>the same day</strong> if there is a <strong>sudden</strong> change in behaviour or confusion, especially with fever, pain, drinking less, not passing urine or drowsiness. If your loved one or you are in danger: <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>In Dear Larbi, <strong>\"What now?\"</strong> first checks whether agitation could be caused by pain, an infection or medicines. The <strong>Diary</strong> shows patterns over days and weeks. And on the <strong>Today</strong> screen your loved one can tap \"I feel restless\" themselves for a calming screen that breathes along with them.</p>",
        },
        "ar": {
            "slug": "dementia-agitation-aggression",
            "title": "الهياج والعدوانية في الخرف: ابحث عن السبب أولًا",
            "short": "الهياج والعدوانية في الخرف",
            "desc": "هل أصبح قريبك المصاب بالخرف فجأة مضطربًا أو غاضبًا أو عدوانيًا؟ غالبًا يكون السبب ألمًا أو عدوى أو ضجيجًا أو مللًا. كيف تجد السبب، وما الذي يساعد في اللحظة نفسها، ومتى تتصل بالطبيب.",
            "seo_title": "الهياج والعدوانية في الخرف | Dear Larbi",
            "seo_desc": "مضطرب أو غاضب أو عدواني فجأة؟ غالبًا يكون وراء ذلك ألم أو عدوى أو ضجيج أو ملل. كيف تجد السبب، وما الذي يساعد في اللحظة نفسها.",
            "lead": "الهياج رسالة في كثير من الأحيان. فمن لم يعد يستطيع أن يقول إنه يتألم أو عطشان أو ليس على ما يرام، يعبّر عن ذلك بطريقة أخرى.",
            "quick": [
                "ابحث عن السبب أولًا: ألم، عدوى، إمساك، عطش، تعب، ضجيج، ملل.",
                "تغيّر مفاجئ في السلوك؟ اتصل بطبيب الأسرة في اليوم نفسه: قد يكون هذيانًا.",
                "حافظ على هدوئك، وتكلّم باختصار وبصوت هادئ، ولا تجادل.",
                "سجّل متى يحدث ذلك: هكذا تكتشف الأنماط.",
                "الأدوية فقط بعد فحص الأسباب، ومع حذر إضافي في الخرف بأجسام ليوي.",
            ],
            "body": """
<h2>لماذا يضطرب الشخص المصاب بالخرف؟</h2>
<p>المصاب بالخرف لا يتعمّد أن يكون صعبًا. فالاضطراب والصراخ والمشي ذهابًا وإيابًا أو العدوانية لها سبب في أغلب الأحيان، حتى لو لم يظهر فورًا. لذلك تنصح إرشادات الرعاية <strong>بالبحث عن الأسباب أولًا</strong> قبل بدء أي علاج. ومن الأسباب الشائعة:</p>
<ul>
<li><strong>الجسم</strong>: ألم، أو عدوى (في المثانة مثلًا)، أو إمساك، أو جوع أو عطش، أو تعب أو نوم سيئ، أو آثار جانبية للأدوية.</li>
<li><strong>الحواس</strong>: ضعف النظر أو السمع، أو الهلوسة.</li>
<li><strong>المحيط</strong>: ضجيج أو أشخاص أكثر من اللازم، حرارة أو برودة زائدة، مكان غير مألوف.</li>
<li><strong>المشاعر والتواصل</strong>: الخوف، أو الملل، أو الشعور بعدم الفهم، أو مهمة صعبة جدًا، أو الإحساس بالاستعجال.</li>
</ul>

<h2>التعرّف على الهذيان</h2>
<p><strong>الهذيان</strong> ارتباك مفاجئ وشديد. وهو شائع لدى المصابين بالخرف، لكن من الصعب ملاحظته لأنه يشبه الخرف. انتبه إذا تغيّر الشخص <strong>في غضون ساعات أو أيام</strong>: ارتباك أكبر بكثير، وانتباه أقل، واضطراب أو على العكس نعاس شديد، وهلوسات، وتغيّر في النوم أو الأكل. ومن أسبابه المحتملة العدوى أو الجفاف أو الإمساك أو الألم أو دواء ما. والهذيان يحتاج إلى طبيب <strong>في اليوم نفسه</strong>.</p>

<h2>ما الذي يساعد في اللحظة نفسها؟</h2>
<ol>
<li><strong>حافظ أنت على هدوئك</strong>: تكلّم بلطف، وبجمل قصيرة، دون جدال أو تصحيح.</li>
<li><strong>اترك مسافة</strong>: لا تقترب كثيرًا، ودعه يمشي قليلًا إن أمكن.</li>
<li><strong>اعترف بالشعور</strong>: «أنت غاضب، أرى ذلك. أنا هنا».</li>
<li><strong>خفّف المؤثرات</strong>: أطفئ التلفاز أو الراديو، وقلّل عدد الأشخاص في الغرفة.</li>
<li><strong>قدّم شيئًا مألوفًا</strong>: موسيقى من أيام شبابه، أو شيئًا ليشربه، أو نزهة هادئة.</li>
<li><strong>احرص على السلامة</strong>: أبعد الأشياء الخطرة، وابتعد أنت إذا شعرت بأنك لست في أمان.</li>
</ol>

<h2>الوقاية من الهياج</h2>
<ul>
<li><strong>ابحث عن الأنماط</strong>: هل يحدث دائمًا في الساعة نفسها، أو أثناء الاغتسال، أو عند وجود زوار؟</li>
<li><strong>برنامج يومي ثابت</strong> يتناوب فيه الراحة والنشاط.</li>
<li><strong>ضوء النهار والحركة</strong> خلال النهار يساعدان على نوم أفضل ليلًا.</li>
<li><strong>قهوة أقل</strong> وكافيين أقل، خاصة بعد الظهر.</li>
<li><strong>أنشطة مناسبة</strong>: ما زال الشخص قادرًا عليه ويحبه يمنحه الهدوء.</li>
</ul>

<h2>وماذا عن الأدوية؟</h2>
<p>لا يفكّر الطبيب في الأدوية المهدّئة إلا بعد فحص أسباب مثل الألم والعدوى والمحيط. ومضادات الذهان في الخرف مخصّصة للحالات الاستثنائية فقط، وخطرها أكبر في الخرف بأجسام ليوي وخرف باركنسون. اقرأ <a href=\"lewy-body-dementia-medication.html\">مقالنا عن الأدوية في الخرف بأجسام ليوي</a>.</p>
<p>ولا تنسَ نفسك. فالهياج والعدوانية صعبان على من يعيشهما. ليس الأمر موجّهًا ضدك شخصيًا، وطلب المساعدة قوة لا ضعف.</p>
""",
            "doctor": "<p>اتصل بطبيب الأسرة <strong>في اليوم نفسه</strong> عند تغيّر <strong>مفاجئ</strong> في السلوك أو ارتباك، خاصة مع حمى أو ألم أو قلة الشرب أو عدم التبوّل أو النعاس. إذا كان قريبك أو كنت أنت في خطر: <a href=\"tel:112\"><bdi>112</bdi></a>.</p>",
            "app": "<p>في Dear Larbi يتحقق قسم <strong>«ماذا أفعل؟»</strong> أولًا مما إذا كان الهياج قد يكون سببه ألم أو عدوى أو أدوية. وتُظهر <strong>اليوميات</strong> الأنماط على مدى أيام وأسابيع. وفي شاشة <strong>اليوم</strong> يستطيع قريبك أن يلمس بنفسه «أشعر بالقلق» ليفتح شاشة تهدئة تتنفس معه.</p>",
        },
    },
    # ------------------------------------------------------------------ 4
    "washing": {
        "en": {
            "slug": "dementia-refuses-to-wash",
            "title": "Someone with dementia refuses to wash: what helps?",
            "short": "Refuses to wash",
            "desc": "Does your loved one with dementia refuse to shower or wash? Why this often happens and practical tips that really help: calm, warmth, privacy and small steps.",
            "seo_title": "Dementia and refusing to wash: what helps? | Dear Larbi",
            "seo_desc": "Does your loved one with dementia refuse to shower or wash? Why it happens and tips that really help: calm, warmth, privacy and small steps.",
            "lead": "Refusing to wash is one of the hardest moments in caring. With a few changes it often becomes calmer, for both of you.",
            "quick": [
                "Find out why: forgetting how, thinking it's already done, embarrassment, fear, cold or pain.",
                "Warm the bathroom and get everything ready beforehand.",
                "Explain one step at a time and let them do what they still can.",
                "Protect their privacy: a towel around the shoulders helps.",
                "Already upset? Postpone and try again later. A wash with a flannel is fine too.",
            ],
            "body": """
<h2>Why does someone refuse to wash?</h2>
<p>Dementia affects memory, the sense of time and even the sense of smell. So a person often no longer notices that it's time to wash, or sincerely believes they have already washed. Other reasons:</p>
<ul>
<li><strong>Forgetting how</strong>: the steps of washing or dressing no longer work.</li>
<li><strong>Embarrassment</strong>: getting help with something so intimate feels uncomfortable.</li>
<li><strong>Fear</strong>: of running water, of falling, of a chilly bathroom.</li>
<li><strong>Physical problems</strong>: pain, stiffness, tiredness.</li>
<li><strong>Low mood</strong>: \"what's the point\". Discuss this with the GP.</li>
</ul>

<h2>Tips that often help</h2>
<ol>
<li><strong>Follow old habits.</strong> Was the person always a bath person, or did they shower in the evening? A different routine can confuse.</li>
<li><strong>Get everything ready before you ask</strong>: towels, flannel, soap, clean clothes. That way nobody has to wait in the cold.</li>
<li><strong>Make it warm and safe</strong>: heat the bathroom, check the water temperature, use a non-slip mat.</li>
<li><strong>One step at a time</strong>: short, calm explanations. \"Here's the flannel. Now your face.\"</li>
<li><strong>Let them do what they can.</strong> A flannel in their hand keeps them involved and gives dignity.</li>
<li><strong>Protect their privacy</strong>: a towel around the shoulders or over the lap, uncover only what is being washed.</li>
<li><strong>No water in the face</strong>: use a hand shower or a jug, and let them hold the shower head themselves if that helps.</li>
<li><strong>Choose the right moment</strong>: for example before visitors arrive or before an outing. If they are already tense or angry, postpone and try again later.</li>
<li><strong>It doesn't always have to be a shower.</strong> A wash at the sink or with a warm flannel is fine too. What matters most: washing hands after the toilet and before meals.</li>
</ol>

<h2>Aids and outside help</h2>
<ul>
<li><strong>Grab rails, a shower chair and a non-slip mat</strong> make washing safer.</li>
<li>An <strong>occupational therapist</strong> can advise on the bathroom and aids.</li>
<li><strong>Home nursing</strong> can help with washing. Ask the GP or your health insurance fund. Sometimes a person accepts help from a nurse more easily than from a son or daughter.</li>
</ul>
""",
            "doctor": "<p>Talk to the GP if the refusal comes with <strong>pain, low mood or a sudden change</strong>, or if you are worried about hygiene or the skin (red patches, small wounds). Sudden confusion or fever: call <strong>the same day</strong>.</p>",
            "app": "<p>In Dear Larbi, <strong>\"What now?\" → \"Refuses to wash or get dressed\"</strong> keeps these steps always at hand. In <strong>Family</strong> you share out the tasks, so not everything falls on one person. And the <strong>Diary</strong> shows which time of day works best.</p>",
        },
        "ar": {
            "slug": "dementia-refuses-to-wash",
            "title": "المصاب بالخرف يرفض الاغتسال: ما الذي يساعد؟",
            "short": "يرفض الاغتسال",
            "desc": "هل يرفض قريبك المصاب بالخرف الاستحمام أو الاغتسال؟ لماذا يحدث ذلك كثيرًا، ونصائح عملية تساعد فعلًا: الهدوء والدفء والخصوصية والخطوات الصغيرة.",
            "seo_title": "الخرف ورفض الاغتسال: ما الذي يساعد؟ | Dear Larbi",
            "seo_desc": "هل يرفض قريبك المصاب بالخرف الاستحمام أو الاغتسال؟ لماذا يحدث ذلك، ونصائح تساعد فعلًا: الهدوء والدفء والخصوصية والخطوات الصغيرة.",
            "lead": "رفض الاغتسال من أصعب لحظات الرعاية. لكن ببعض التعديلات يصبح الأمر في الغالب أهدأ لكليكما.",
            "quick": [
                "ابحث عن السبب: نسيان الطريقة، أو الاعتقاد بأنه اغتسل، أو الحياء، أو الخوف، أو البرد، أو الألم.",
                "دفّئ الحمّام وجهّز كل شيء مسبقًا.",
                "اشرح خطوة واحدة في كل مرة، ودعه يفعل ما زال يستطيع فعله.",
                "احترم خصوصيته: منشفة على الكتفين تساعد.",
                "هل هو غاضب أصلًا؟ أجّل الأمر وحاول لاحقًا. الغسل بقفاز الاستحمام جيد أيضًا.",
            ],
            "body": """
<h2>لماذا يرفض الشخص الاغتسال؟</h2>
<p>يؤثر الخرف في الذاكرة والإحساس بالوقت وحتى في حاسة الشم. لذلك كثيرًا ما لا ينتبه الشخص إلى أن وقت الاغتسال قد حان، أو يعتقد بصدق أنه اغتسل. ومن الأسباب الأخرى:</p>
<ul>
<li><strong>نسيان الطريقة</strong>: لم يعد يتذكر خطوات الاغتسال أو ارتداء الملابس.</li>
<li><strong>الحياء</strong>: تلقّي المساعدة في أمر بهذه الخصوصية أمر محرج.</li>
<li><strong>الخوف</strong>: من الماء الجاري، أو من السقوط، أو من حمّام بارد.</li>
<li><strong>مشكلات جسدية</strong>: ألم، أو تيبّس، أو تعب.</li>
<li><strong>الحزن</strong>: «لا فائدة». ناقش ذلك مع طبيب الأسرة.</li>
</ul>

<h2>نصائح تساعد في الغالب</h2>
<ol>
<li><strong>اتبع عاداته القديمة.</strong> هل كان يفضّل الحوض، أو يستحم في المساء؟ تغيير الروتين قد يربكه.</li>
<li><strong>جهّز كل شيء قبل أن تطلب</strong>: المناشف، وقفاز الاستحمام، والصابون، والملابس النظيفة. هكذا لا ينتظر أحد في البرد.</li>
<li><strong>اجعل المكان دافئًا وآمنًا</strong>: دفّئ الحمّام، وتحقّق من حرارة الماء، واستعمل سجادة مانعة للانزلاق.</li>
<li><strong>خطوة واحدة في كل مرة</strong>: شرح قصير وهادئ. «هذا قفاز الاستحمام. الآن وجهك».</li>
<li><strong>دعه يفعل ما يستطيع.</strong> قفاز الاستحمام في يده يجعله مشاركًا ويحفظ كرامته.</li>
<li><strong>احترم الخصوصية</strong>: منشفة على الكتفين أو على الحجر، ولا تكشف إلا الجزء الذي يُغسل.</li>
<li><strong>لا ماء على الوجه</strong>: استعمل دشًّا يدويًا أو إبريقًا، ودعه يمسك رأس الدش بنفسه إذا كان ذلك يساعده.</li>
<li><strong>اختر الوقت المناسب</strong>: مثلًا قبل قدوم الزوار أو قبل نزهة. وإذا كان متوترًا أو غاضبًا أصلًا، فأجّل الأمر وحاول من جديد لاحقًا.</li>
<li><strong>ليس من الضروري أن يكون استحمامًا دائمًا.</strong> الغسل عند المغسلة أو بقفاز دافئ جيد أيضًا. الأهم هو غسل اليدين بعد المرحاض وقبل الأكل.</li>
</ol>

<h2>أدوات مساعدة ودعم من الخارج</h2>
<ul>
<li><strong>مقابض الإمساك، وكرسي الاستحمام، والسجادة المانعة للانزلاق</strong> تجعل الاغتسال أكثر أمانًا.</li>
<li>يستطيع <strong>أخصائي العلاج الوظيفي</strong> أن ينصحك بشأن الحمّام والأدوات المساعدة.</li>
<li><strong>التمريض المنزلي</strong> يمكن أن يساعد في الاغتسال. اسأل عنه طبيب الأسرة أو صندوق التأمين الصحي. فأحيانًا يتقبّل الشخص المساعدة من ممرض أسهل مما يتقبّلها من ابنه أو ابنته.</li>
</ul>
""",
            "doctor": "<p>تحدّث مع طبيب الأسرة إذا كان الرفض مصحوبًا <strong>بألم أو حزن أو تغيّر مفاجئ</strong>، أو إذا كنت قلقًا بشأن النظافة أو الجلد (بقع حمراء، جروح صغيرة). ارتباك مفاجئ أو حمى: اتصل <strong>في اليوم نفسه</strong>.</p>",
            "app": "<p>في Dear Larbi تبقى هذه الخطوات في متناول يدك دائمًا تحت <strong>«ماذا أفعل؟» ← «يرفض الاغتسال أو ارتداء الملابس»</strong>. وفي قسم <strong>العائلة</strong> توزّعون المهام حتى لا يقع كل شيء على شخص واحد. وتُظهر <strong>اليوميات</strong> أي وقت من اليوم ينجح فيه الأمر أكثر.</p>",
        },
    },
    # ------------------------------------------------------------------ 5
    "lbd": {
        "en": {
            "slug": "what-is-lewy-body-dementia",
            "title": "What is Lewy body dementia? An explanation for families",
            "short": "What is Lewy body dementia?",
            "desc": "Lewy body dementia explained in plain language: the typical symptoms (hallucinations, fluctuations, movement, sleep), how it is diagnosed, what helps and what families should watch for.",
            "seo_title": "What is Lewy body dementia? | Dear Larbi",
            "seo_desc": "Lewy body dementia in plain language: typical symptoms such as hallucinations and fluctuations, the diagnosis, what helps and what families should watch for.",
            "lead": "Your loved one has been diagnosed with Lewy body dementia, or the doctor suspects it. What does that mean? Here are the most important things to know, without jargon.",
            "quick": [
                "Lewy body dementia is one of the most common forms of dementia.",
                "Typical: seeing things that aren't there, big swings from day to day, slower movement and restless sleep.",
                "Memory is often less affected at first than in Alzheimer's.",
                "There is no cure, but treatment and good care help.",
                "Important: antipsychotics can be dangerous in this form. Always say it is Lewy body dementia.",
            ],
            "body": """
<h2>What happens in the brain?</h2>
<p>In Lewy body dementia, tiny clumps of protein (\"Lewy bodies\") form in nerve cells in the brain. They build up in the areas responsible for thinking, vision and movement. Exactly how they cause damage is not yet well understood. The illness usually starts after 65, develops slowly and gets worse over several years. It is rarely inherited.</p>
<p>You may also hear the term <strong>Lewy body disease</strong>. Doctors sometimes prefer it, because not everyone with the condition has dementia yet.</p>

<h2>The typical symptoms</h2>
<ul>
<li><strong>Hallucinations</strong>: seeing (sometimes hearing or smelling) things that aren't there. Often people or animals, very vivid. Read <a href=\"lewy-body-dementia-hallucinations.html\">what you can do about hallucinations</a>.</li>
<li><strong>Fluctuations</strong>: clear one day or one hour, confused or very sleepy the next. This can change unexpectedly, within minutes or hours.</li>
<li><strong>Movement</strong>: slower movement, stiff muscles, tremor, unsteady walking and falls, as in Parkinson's.</li>
<li><strong>Sleep</strong>: talking in their sleep, \"acting out\" dreams (hitting, shouting), and sleeping a lot during the day.</li>
<li><strong>Thinking</strong>: slower thinking, difficulty understanding, judging and estimating distances. Memory is often only badly affected later on.</li>
<li><strong>Other</strong>: fainting or dizziness when standing up, swallowing problems, low mood and anxiety.</li>
</ul>

<h2>How is it diagnosed?</h2>
<p>No single test proves it straight away. The doctor looks at the whole picture: the symptoms (especially the typical combination above), tests of thinking, blood tests to rule out other causes, and sometimes brain scans. This is often done in a memory clinic or by a neurologist or geriatrician.</p>

<h2>What helps?</h2>
<ul>
<li><strong>Dementia medicines</strong> (cholinesterase inhibitors) can help thinking and sometimes hallucinations.</li>
<li><strong>Other medicines</strong> can help with specific problems, for example movement problems or the typical dream sleep disorder. The doctor weighs up the pros and cons each time, because some medicines can make other symptoms worse.</li>
<li><strong>Therapy</strong>: physiotherapy for movement and falls, occupational therapy for daily life, speech and language therapy for swallowing and speech problems.</li>
<li><strong>Adapting the home</strong>: good lighting, nothing to trip over, grab rails and handrails.</li>
<li><strong>Calm and routine</strong>, and understanding for the good and the bad days.</li>
</ul>

<h2>What should families pay extra attention to?</h2>
<ul>
<li><strong>Antipsychotics</strong> can cause severe reactions in Lewy body dementia. Read <a href=\"lewy-body-dementia-medication.html\">our article on medicines</a> and carry a card with the diagnosis.</li>
<li><strong>Falls</strong>: take care when standing up (blood pressure) and make sure there is a safe route to the toilet, also at night.</li>
<li><strong>Swallowing</strong>: choking can lead to pneumonia. Ask a speech and language therapist for advice if your loved one often coughs while eating.</li>
<li><strong>Sudden worsening</strong> is not always \"the illness\": it can also be <a href=\"dementia-delirium-sudden-confusion.html\">delirium</a>.</li>
</ul>
""",
            "doctor": "<p>Call the GP if symptoms <strong>suddenly</strong> get much worse, after a fall with a head injury, with a high fever, or if your loved one is drinking or eating much less. If they are unconscious, severely short of breath or have had a bad fall: <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Choose \"Lewy body dementia\" in Dear Larbi and everything adapts: the tips, the warnings, the Diary (with fluctuations and hallucinations) and the <strong>medical alert card</strong> with a warning about antipsychotics. That way the whole family has the same information.</p>",
        },
        "ar": {
            "slug": "what-is-lewy-body-dementia",
            "title": "ما هو الخرف بأجسام ليوي؟ شرح للعائلات",
            "short": "ما هو الخرف بأجسام ليوي؟",
            "desc": "الخرف بأجسام ليوي بلغة بسيطة: الأعراض المميّزة (الهلوسة، والتقلّبات، والحركة، والنوم)، وكيف يُشخَّص، وما الذي يساعد، وما الذي يجب أن تنتبه إليه العائلة.",
            "seo_title": "ما هو الخرف بأجسام ليوي؟ | Dear Larbi",
            "seo_desc": "الخرف بأجسام ليوي بلغة بسيطة: الأعراض المميّزة مثل الهلوسة والتقلّبات، والتشخيص، وما الذي يساعد، وما الذي يجب أن تنتبه إليه العائلة.",
            "lead": "شُخّص قريبك بالخرف بأجسام ليوي، أو يشتبه الطبيب في ذلك. ماذا يعني هذا؟ إليك أهم ما يجب أن تعرفه، دون مصطلحات معقّدة.",
            "quick": [
                "الخرف بأجسام ليوي من أكثر أنواع الخرف شيوعًا.",
                "من علاماته المميّزة: رؤية أشياء غير موجودة، وتقلّبات كبيرة من يوم لآخر، وبطء الحركة، والنوم المضطرب.",
                "تتأثر الذاكرة في البداية غالبًا أقل مما في مرض ألزهايمر.",
                "لا يوجد شفاء، لكن العلاج والرعاية الجيدة يساعدان.",
                "مهم: قد تكون مضادات الذهان خطيرة في هذا النوع. قل دائمًا إن الأمر يتعلق بالخرف بأجسام ليوي.",
            ],
            "body": """
<h2>ماذا يحدث في الدماغ؟</h2>
<p>في الخرف بأجسام ليوي تتكوّن كتل صغيرة من البروتين («أجسام ليوي») داخل الخلايا العصبية في الدماغ. وتتراكم في المناطق المسؤولة عن التفكير والرؤية والحركة. ولا يُعرف بعد بدقة كيف تُحدث الضرر. يبدأ المرض عادة بعد سن 65، ويتطور ببطء، ويزداد سوءًا على مدى عدة سنوات. ونادرًا ما يكون وراثيًا.</p>
<p>قد تسمع أيضًا مصطلح <strong>مرض أجسام ليوي</strong>. ويفضّله الأطباء أحيانًا، لأن ليس كل من يعاني هذا المرض مصابًا بالخرف بعد.</p>

<h2>الأعراض المميّزة</h2>
<ul>
<li><strong>الهلوسة</strong>: رؤية أشياء غير موجودة (وأحيانًا سماعها أو شمّها). غالبًا أشخاص أو حيوانات، وبشكل حيّ جدًا. اقرأ <a href=\"lewy-body-dementia-hallucinations.html\">ماذا تفعل عند الهلوسة</a>.</li>
<li><strong>التقلّبات</strong>: صافي الذهن في يوم أو ساعة، ومرتبك أو شديد النعاس في الوقت التالي. وقد يتغيّر ذلك بشكل غير متوقع خلال دقائق أو ساعات.</li>
<li><strong>الحركة</strong>: بطء الحركة، وتيبّس العضلات، والرعشة، وعدم الثبات في المشي والسقوط، كما في مرض باركنسون.</li>
<li><strong>النوم</strong>: الكلام أثناء النوم، و«تمثيل» الأحلام (الضرب، الصراخ)، والنوم كثيرًا خلال النهار.</li>
<li><strong>التفكير</strong>: بطء التفكير، وصعوبة الفهم والحكم وتقدير المسافات. وغالبًا لا تتأثر الذاكرة بشدة إلا في مرحلة لاحقة.</li>
<li><strong>أعراض أخرى</strong>: الإغماء أو الدوخة عند الوقوف، وصعوبات البلع، والحزن والقلق.</li>
</ul>

<h2>كيف يُشخَّص؟</h2>
<p>لا يوجد فحص واحد يثبته مباشرة. ينظر الطبيب إلى الصورة كاملة: الأعراض (خاصة المجموعة المميّزة المذكورة أعلاه)، واختبارات القدرات الذهنية، وتحاليل الدم لاستبعاد أسباب أخرى، وأحيانًا تصوير الدماغ. وغالبًا ما يتم ذلك في عيادة للذاكرة أو لدى طبيب أعصاب أو طبيب مختص في طب الشيخوخة.</p>

<h2>ما الذي يساعد؟</h2>
<ul>
<li><strong>أدوية الخرف</strong> (مثبطات الكولينستراز) قد تساعد التفكير، وأحيانًا تخفّف الهلوسة.</li>
<li><strong>أدوية أخرى</strong> قد تساعد في مشكلات محددة، مثل اضطرابات الحركة أو اضطراب نوم الأحلام المميّز. ويوازن الطبيب في كل مرة بين الفوائد والأضرار، لأن بعض الأدوية قد تزيد أعراضًا أخرى سوءًا.</li>
<li><strong>العلاجات</strong>: العلاج الطبيعي للحركة والسقوط، والعلاج الوظيفي للحياة اليومية، وعلاج النطق للبلع والكلام.</li>
<li><strong>تكييف البيت</strong>: إضاءة جيدة، ولا عوائق يُتعثّر بها، ومقابض ودرابزين.</li>
<li><strong>الهدوء والروتين</strong>، والتفهّم للأيام الجيدة والسيئة.</li>
</ul>

<h2>ما الذي يجب أن تنتبه إليه العائلة بشكل خاص؟</h2>
<ul>
<li><strong>مضادات الذهان</strong> قد تسبب تفاعلات شديدة في الخرف بأجسام ليوي. اقرأ <a href=\"lewy-body-dementia-medication.html\">مقالنا عن الأدوية</a> واحمل بطاقة فيها التشخيص.</li>
<li><strong>السقوط</strong>: انتبه عند الوقوف (ضغط الدم)، واحرص على طريق آمن إلى المرحاض، حتى في الليل.</li>
<li><strong>البلع</strong>: الشَّرَق قد يؤدي إلى التهاب رئوي. اطلب نصيحة أخصائي النطق إذا كان قريبك يسعل كثيرًا أثناء الأكل.</li>
<li><strong>التدهور المفاجئ</strong> ليس دائمًا «المرض»: قد يكون أيضًا <a href=\"dementia-delirium-sudden-confusion.html\">هذيانًا</a>.</li>
</ul>
""",
            "doctor": "<p>اتصل بطبيب الأسرة إذا ساءت الأعراض <strong>فجأة</strong> بشكل كبير، أو بعد سقوط مع إصابة في الرأس، أو عند حمى مرتفعة، أو إذا صار قريبك يشرب أو يأكل أقل بكثير. عند فقدان الوعي أو ضيق التنفس الشديد أو السقوط الخطير: <a href=\"tel:112\"><bdi>112</bdi></a>.</p>",
            "app": "<p>اختر «الخرف بأجسام ليوي» في Dear Larbi فيتكيّف كل شيء: النصائح، والتحذيرات، واليوميات (مع التقلّبات والهلوسة)، و<strong>بطاقة التنبيه الطبية</strong> مع تحذير من مضادات الذهان. وهكذا تكون لدى العائلة كلها المعلومات نفسها.</p>",
        },
    },
    # ------------------------------------------------------------------ 6
    "delirium": {
        "en": {
            "slug": "dementia-delirium-sudden-confusion",
            "title": "Delirium in dementia: recognising sudden confusion",
            "short": "Recognising delirium",
            "desc": "Is your loved one with dementia suddenly much more confused, drowsy or restless? It may be delirium: serious but often treatable. How to recognise it, the causes and how to act quickly.",
            "seo_title": "Delirium in dementia: sudden confusion | Dear Larbi",
            "seo_desc": "Suddenly much more confused, drowsy or restless? It may be delirium: serious but often treatable. How to recognise it and how to act quickly.",
            "lead": "Delirium looks like \"the dementia getting worse\", but it is something else: sudden confusion with a physical cause. Acting quickly makes the difference.",
            "quick": [
                "Delirium is sudden, severe confusion: it develops over hours or days.",
                "It is common in people with dementia and easy to miss.",
                "There is often a cause behind it: infection, dehydration, constipation, pain, a medicine.",
                "Call the GP the same day. Don't wait for it to pass on its own.",
                "If they are seriously ill or in danger: 112.",
            ],
            "body": """
<h2>What is delirium?</h2>
<p>Delirium is a <strong>sudden change</strong> in thinking: someone becomes much more confused, disoriented or unable to concentrate. These things can also be present in dementia, but in delirium they happen <strong>quickly</strong>, over hours or days. Older people and people with dementia get it much more often, especially in hospital.</p>
<p>Delirium is serious and can, rarely, be life-threatening, but it is often treatable. When the causes are found and dealt with, most people recover within a few days. Sometimes it takes longer.</p>

<h2>How do you recognise it?</h2>
<ul>
<li>Much more confused than usual, or confused in a different way.</li>
<li>Difficulty keeping attention on something.</li>
<li><strong>Restless, irritable or aggressive</strong> (\"hyperactive\" delirium), <strong>or on the contrary very quiet, drowsy and withdrawn</strong> (\"hypoactive\" delirium, which is often missed).</li>
<li>New hallucinations or suspicion.</li>
<li>Sleeping or eating differently, drinking less.</li>
<li>Swings over the course of the day.</li>
</ul>
<p><strong>Take care in Lewy body dementia:</strong> fluctuations and hallucinations are already part of it, so delirium is even easier to miss. Take every sudden or unexpected change seriously.</p>

<h2>What are the causes?</h2>
<p>Almost anything can trigger delirium, and often there are several causes at once. The most common:</p>
<ul>
<li><strong>Infection</strong>, for example of the bladder or lungs.</li>
<li><strong>Dehydration</strong> and not eating enough.</li>
<li><strong>Constipation</strong> or being unable to pass urine.</li>
<li><strong>Pain</strong>.</li>
<li><strong>Medicines</strong>: a new medicine, a different dose or stopping suddenly.</li>
<li>An operation, a fall, poor sleep, new surroundings.</li>
</ul>

<h2>What do you do?</h2>
<ol>
<li><strong>Call the GP the same day</strong> and say: \"I think it may be delirium, he or she has been much more confused since yesterday.\" Don't wait.</li>
<li><strong>Write down what you see</strong>: since when, what has changed, fever, passing urine, drinking, new medicines.</li>
<li><strong>Take the list of medicines</strong> to the doctor or hospital.</li>
<li><strong>Keep reassuring</strong>: a calm voice, familiar faces, good light during the day and quiet at night, glasses and hearing aids on.</li>
<li><strong>Encourage drinking</strong>, if that is safe.</li>
</ol>

<h2>Preventing delirium</h2>
<ul>
<li>Enough to drink and eat, and keeping an eye on bowel movements.</li>
<li>Getting infections and pain treated quickly.</li>
<li>Wearing glasses and hearing aids, with a clock and calendar in view.</li>
<li>Moving during the day, a good night's sleep.</li>
<li>During a hospital stay: bring familiar things, be there as much as possible, and tell staff what your loved one is \"normally\" like.</li>
</ul>
""",
            "doctor": "<p>Suspected delirium means: a doctor <strong>the same day</strong>. Does your loved one seem <strong>seriously or suddenly very ill</strong> (high fever, short of breath, impossible to wake)? Call <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>The <strong>Diary</strong> in Dear Larbi shows what your loved one is \"normally\" like, so you notice a sudden change sooner and can give the doctor clear information. Under <strong>\"What now?\"</strong> you will find the steps for \"suddenly much drowsier or more confused than yesterday\".</p>",
        },
        "ar": {
            "slug": "dementia-delirium-sudden-confusion",
            "title": "الهذيان والخرف: التعرّف على الارتباك المفاجئ",
            "short": "التعرّف على الهذيان",
            "desc": "هل أصبح قريبك المصاب بالخرف فجأة أكثر ارتباكًا أو نعاسًا أو اضطرابًا بكثير؟ قد يكون ذلك هذيانًا: حالة خطيرة لكنها غالبًا قابلة للعلاج. كيف تتعرّف عليه، وما أسبابه، وكيف تتصرف بسرعة.",
            "seo_title": "الهذيان والخرف: الارتباك المفاجئ | Dear Larbi",
            "seo_desc": "أكثر ارتباكًا أو نعاسًا أو اضطرابًا فجأة؟ قد يكون هذيانًا: حالة خطيرة لكنها غالبًا قابلة للعلاج. كيف تتعرّف عليه وكيف تتصرف بسرعة.",
            "lead": "يبدو الهذيان كأنه «الخرف يزداد سوءًا»، لكنه شيء آخر: ارتباك مفاجئ له سبب جسدي. والتصرف السريع يصنع الفرق.",
            "quick": [
                "الهذيان ارتباك مفاجئ وشديد: يظهر خلال ساعات أو أيام.",
                "وهو شائع لدى المصابين بالخرف ومن السهل أن يفوتك.",
                "غالبًا يكون وراءه سبب: عدوى، أو جفاف، أو إمساك، أو ألم، أو دواء.",
                "اتصل بطبيب الأسرة في اليوم نفسه. لا تنتظر أن يزول من تلقاء نفسه.",
                "عند المرض الشديد أو الخطر: 112.",
            ],
            "body": """
<h2>ما هو الهذيان؟</h2>
<p>الهذيان <strong>تغيّر مفاجئ</strong> في التفكير: يصبح الشخص أكثر ارتباكًا بكثير، أو تائهًا، أو عاجزًا عن التركيز. وقد توجد هذه الأمور في الخرف أيضًا، لكنها في الهذيان تحدث <strong>بسرعة</strong>، خلال ساعات أو أيام. ويصيب كبار السن والمصابين بالخرف أكثر بكثير، خاصة في المستشفى.</p>
<p>الهذيان حالة خطيرة، وقد يهدد الحياة في حالات نادرة، لكنه غالبًا يُعالَج جيدًا. فعندما تُكتشف الأسباب وتُعالج، يتحسّن معظم الناس خلال أيام قليلة. وأحيانًا يستغرق الأمر وقتًا أطول.</p>

<h2>كيف تتعرّف عليه؟</h2>
<ul>
<li>ارتباك أكبر بكثير من المعتاد، أو ارتباك بطريقة مختلفة.</li>
<li>صعوبة في الحفاظ على الانتباه.</li>
<li><strong>اضطراب أو سرعة انفعال أو عدوانية</strong> (الهذيان «النشط»)، <strong>أو على العكس هدوء شديد ونعاس وانطواء</strong> (الهذيان «الخامل»، وكثيرًا ما يفوت الناس).</li>
<li>هلوسات أو شكوك جديدة.</li>
<li>تغيّر في النوم أو الأكل، وشرب أقل.</li>
<li>تقلّبات خلال اليوم.</li>
</ul>
<p><strong>انتبه في الخرف بأجسام ليوي:</strong> التقلّبات والهلوسة جزء منه أصلًا، مما يجعل الهذيان أسهل في أن يفوتك. خذ كل تغيّر مفاجئ أو غير متوقع على محمل الجد.</p>

<h2>ما أسبابه؟</h2>
<p>يمكن لأي شيء تقريبًا أن يثير الهذيان، وغالبًا تجتمع عدة أسباب في الوقت نفسه. أكثرها شيوعًا:</p>
<ul>
<li><strong>العدوى</strong>، مثلًا في المثانة أو الرئتين.</li>
<li><strong>الجفاف</strong> وقلة الأكل.</li>
<li><strong>الإمساك</strong> أو عدم القدرة على التبوّل.</li>
<li><strong>الألم</strong>.</li>
<li><strong>الأدوية</strong>: دواء جديد، أو جرعة مختلفة، أو التوقف المفاجئ.</li>
<li>عملية جراحية، أو سقوط، أو نوم سيئ، أو محيط جديد.</li>
</ul>

<h2>ماذا تفعل؟</h2>
<ol>
<li><strong>اتصل بطبيب الأسرة في اليوم نفسه</strong> وقل: «أظن أنه هذيان، فهو (أو هي) أكثر ارتباكًا بكثير منذ الأمس». لا تنتظر.</li>
<li><strong>سجّل ما تراه</strong>: منذ متى، وما الذي تغيّر، والحمى، والتبوّل، والشرب، والأدوية الجديدة.</li>
<li><strong>خذ قائمة الأدوية</strong> معك إلى الطبيب أو المستشفى.</li>
<li><strong>استمر في الطمأنة</strong>: صوت هادئ، ووجوه مألوفة، وضوء جيد في النهار وهدوء في الليل، والنظارات والسماعة في مكانها.</li>
<li><strong>شجّعه على الشرب</strong>، إذا كان ذلك آمنًا.</li>
</ol>

<h2>الوقاية من الهذيان</h2>
<ul>
<li>الشرب والأكل بما يكفي، ومراقبة التبرّز.</li>
<li>علاج العدوى والألم بسرعة.</li>
<li>ارتداء النظارات والسماعة، ووضع ساعة وتقويم في مكان ظاهر.</li>
<li>الحركة خلال النهار، والنوم الجيد في الليل.</li>
<li>عند دخول المستشفى: خذ معك أشياء مألوفة، وكن حاضرًا قدر الإمكان، وأخبر الطاقم كيف يكون قريبك «في العادة».</li>
</ul>
""",
            "doctor": "<p>الاشتباه في الهذيان يعني: طبيبًا <strong>في اليوم نفسه</strong>. هل يبدو قريبك <strong>مريضًا جدًا أو تدهورت حالته فجأة</strong> (حمى مرتفعة، ضيق في التنفس، لا يمكن إيقاظه)؟ اتصل بـ<a href=\"tel:112\"><bdi>112</bdi></a>.</p>",
            "app": "<p>تُظهر <strong>اليوميات</strong> في Dear Larbi كيف يكون قريبك «في العادة»، فتلاحظ التغيّر المفاجئ أسرع وتعطي الطبيب معلومات واضحة. وتحت <strong>«ماذا أفعل؟»</strong> تجد الخطوات الخاصة بحالة «أكثر نعاسًا أو ارتباكًا بكثير من الأمس فجأة».</p>",
        },
    },
    # ------------------------------------------------------------------ 7
    "belgium": {
        "en": {
            "slug": "dementia-help-belgium",
            "title": "Dementia help in Belgium: where can you turn?",
            "short": "Dementia help in Belgium",
            "desc": "An overview for families across Belgium: free dementia helplines, family groups and Alzheimer Cafés, expertise centres, home nursing, respite at home, day care and short stays. Where do you start?",
            "seo_title": "Dementia help in Belgium: where to turn | Dear Larbi",
            "seo_desc": "For families in Belgium: free dementia helplines, family groups and Alzheimer Cafés, expertise centres, home nursing, respite, day care and short stays.",
            "lead": "After the diagnosis, many families feel alone. Yet there is a lot of help in Belgium. This is where you can start.",
            "quick": [
                "Free helplines: Dementielijn (Dutch) 0800 88 100, Ligue Alzheimer (French) 0800 15 225.",
                "Meet others: family groups, dementia cafés and Alzheimer Cafés across Flanders, Wallonia and Brussels.",
                "Advice and referral: the regional dementia expertise centres in Flanders (dementie.be).",
                "Practical help: the GP, the social service of your health insurance fund, home nursing.",
                "Time to breathe: day care, short stays and respite at home with Baluchon Alzheimer.",
            ],
            "body": """
<h2>1. Someone to listen, and information</h2>
<ul>
<li><strong>Dementielijn of Alzheimer Liga Vlaanderen</strong> (in Dutch): <a href=\"tel:080088100\">0800&nbsp;88&nbsp;100</a> (free). A team of experts and people with lived experience listens to your questions and your story.</li>
<li><strong>Ligue Alzheimer</strong> (in French, Wallonia and Brussels): <a href=\"tel:080015225\">0800&nbsp;15&nbsp;225</a> (free). Information, a listening ear and guidance to activities near you.</li>
<li>When you simply need someone to talk to, day and night: <strong>Tele-Onthaal</strong> <a href=\"tel:106\">106</a> (Dutch) or <strong>Télé-Accueil</strong> <a href=\"tel:107\">107</a> (French).</li>
</ul>

<h2>2. Meeting other families</h2>
<p>Talking with people who are going through the same thing often helps more than you expect. In Flanders, Alzheimer Liga Vlaanderen runs more than 100 regional <strong>dementia family groups</strong> (also for young-onset dementia), along with themed <strong>dementia cafés</strong> and <strong>drop-in centres</strong> you can visit without an appointment. In Wallonia and Brussels, the Ligue Alzheimer organises <strong>Alzheimer Cafés</strong>, support groups and talks in every province. Taking part is usually free.</p>

<h2>3. Tailored advice: the dementia expertise centres</h2>
<p>Flanders has a central Expertisecentrum Dementie Vlaanderen and regional <strong>dementia expertise centres</strong>. You can go to them for information and advice, and they will refer you to help in your area. You can find them via <a href=\"https://www.dementie.be\" rel=\"noopener\">dementie.be</a>. In Wallonia and Brussels, the Ligue Alzheimer is the best place to start.</p>

<h2>4. Practical help at home</h2>
<ul>
<li><strong>The GP</strong> is your first point of contact, also for a referral to a memory clinic, geriatrician or neurologist.</li>
<li><strong>The social service of your health insurance fund</strong> (ziekenfonds / mutualité) helps with allowances, grants, aids and arranging care.</li>
<li><strong>Home nursing</strong> helps with washing and medicines, for example, and <strong>family care services</strong> help with housework and daily care.</li>
<li>Ask your <strong>municipality</strong> whether there is a carer's allowance or other support for carers. In Wallonia and Brussels, ask about the official status of <em>aidant proche</em> (family carer) as well.</li>
</ul>

<h2>5. Time to breathe</h2>
<ul>
<li><strong>Day care</strong> (a day care centre): your loved one goes one or more days a week to a place with activities and care.</li>
<li><strong>A short stay</strong> in a care home: a few days or weeks, for example while you are on holiday or ill yourself.</li>
<li><strong>Baluchon Alzheimer Belgique</strong> offers respite at home: someone takes over in your loved one's own home, respecting their habits, for example if you go away for a few days.</li>
<li>Volunteers and sitting services can also give you a few hours off. In Wallonia and Brussels, the <strong>Aidants Proches</strong> associations support family carers.</li>
</ul>
<p>Accepting help is not failing. It is what lets you keep going for longer. Also read <a href=\"carer-looking-after-yourself.html\">looking after yourself as a carer</a>.</p>
""",
            "doctor": "<p>For medical questions, the <strong>GP</strong> is your first step. Out of hours: the <strong>GP out-of-hours service</strong> via <a href=\"tel:1733\">1733</a>. If a life is in danger: <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>In Dear Larbi the important helplines for your country are always under <strong>Help</strong>. In <strong>Family</strong> you put the numbers of the GP, home nursing and day care together, so everyone has them. And with \"ask for help\" you send the family a concrete request.</p>",
        },
        "ar": {
            "slug": "dementia-help-belgium",
            "title": "المساعدة في حالات الخرف في بلجيكا: إلى أين تتوجه؟",
            "short": "المساعدة في بلجيكا",
            "desc": "نظرة عامة للعائلات في كل أنحاء بلجيكا: خطوط هاتفية مجانية للخرف، ومجموعات العائلات ومقاهي ألزهايمر، ومراكز الخبرة، والتمريض المنزلي، والاستراحة في البيت، والرعاية النهارية والإقامة القصيرة. من أين تبدأ؟",
            "seo_title": "المساعدة في حالات الخرف في بلجيكا | Dear Larbi",
            "seo_desc": "للعائلات في بلجيكا: خطوط مجانية للخرف، ومجموعات العائلات ومقاهي ألزهايمر، ومراكز الخبرة، والتمريض المنزلي، والاستراحة والرعاية النهارية.",
            "lead": "بعد التشخيص تشعر عائلات كثيرة بالوحدة. ومع ذلك توجد في بلجيكا مساعدة كثيرة. هذا هو المكان الذي تستطيع أن تبدأ منه.",
            "quick": [
                "خطوط مجانية: Dementielijn (بالهولندية) \u20660800\u00a088\u00a0100\u2069، وLigue Alzheimer (بالفرنسية) \u20660800\u00a015\u00a0225\u2069.",
                "لقاء الآخرين: مجموعات العائلات ومقاهي الخرف ومقاهي ألزهايمر في فلاندرز ووالونيا وبروكسل.",
                "النصيحة والتوجيه: مراكز الخبرة الإقليمية للخرف في فلاندرز (dementie.be).",
                "مساعدة عملية: طبيب الأسرة، والمصلحة الاجتماعية لصندوق التأمين الصحي، والتمريض المنزلي.",
                "لتلتقط أنفاسك: الرعاية النهارية، والإقامة القصيرة، والاستراحة في البيت مع Baluchon Alzheimer.",
            ],
            "body": """
<h2>1. من يستمع إليك، والمعلومات</h2>
<ul>
<li><strong>خط الخرف Dementielijn التابع لـ Alzheimer Liga Vlaanderen</strong> (بالهولندية): <a href=\"tel:080088100\"><bdi>0800&nbsp;88&nbsp;100</bdi></a> (مجاني). فريق من الخبراء وأشخاص عاشوا التجربة يستمع إلى أسئلتك وقصتك.</li>
<li><strong>Ligue Alzheimer</strong> (بالفرنسية، في والونيا وبروكسل): <a href=\"tel:080015225\"><bdi>0800&nbsp;15&nbsp;225</bdi></a> (مجاني). معلومات واستماع وتوجيه إلى الأنشطة القريبة منك.</li>
<li>عندما تحتاج ببساطة إلى من تتحدث إليه، ليلًا ونهارًا: <strong>Tele-Onthaal</strong> <a href=\"tel:106\"><bdi>106</bdi></a> (بالهولندية) أو <strong>Télé-Accueil</strong> <a href=\"tel:107\"><bdi>107</bdi></a> (بالفرنسية).</li>
</ul>

<h2>2. لقاء عائلات أخرى</h2>
<p>الحديث مع أشخاص يمرّون بالتجربة نفسها يساعد غالبًا أكثر مما تتوقع. في فلاندرز تنظّم Alzheimer Liga Vlaanderen أكثر من 100 <strong>مجموعة عائلية للخرف</strong> في المناطق (ومنها مجموعات للخرف المبكر)، إلى جانب <strong>مقاهي الخرف</strong> ذات المواضيع، و<strong>بيوت الاستقبال</strong> التي يمكنك زيارتها دون موعد. وفي والونيا وبروكسل تنظّم Ligue Alzheimer <strong>مقاهي ألزهايمر</strong> ومجموعات حوار ومحاضرات في كل المقاطعات. والمشاركة مجانية في الغالب.</p>

<h2>3. نصيحة تناسبك: مراكز الخبرة للخرف</h2>
<p>في فلاندرز يوجد مركز Expertisecentrum Dementie Vlaanderen و<strong>مراكز خبرة إقليمية للخرف</strong>. يمكنك أن تتوجه إليها للحصول على معلومات ونصائح، وهي توجّهك إلى المساعدة القريبة منك. تجدها عبر <a href=\"https://www.dementie.be\" rel=\"noopener\">dementie.be</a>. وفي والونيا وبروكسل تُعد Ligue Alzheimer أفضل نقطة للبداية.</p>

<h2>4. المساعدة العملية في البيت</h2>
<ul>
<li><strong>طبيب الأسرة</strong> هو أول من تتوجه إليه، وكذلك للإحالة إلى عيادة الذاكرة أو طبيب الشيخوخة أو طبيب الأعصاب.</li>
<li><strong>المصلحة الاجتماعية لصندوق التأمين الصحي</strong> (ziekenfonds / mutualité) تساعدك في المنح والتعويضات والأدوات المساعدة وتنظيم الرعاية.</li>
<li><strong>التمريض المنزلي</strong> يساعد مثلًا في الاغتسال والأدوية، و<strong>خدمات المساعدة العائلية</strong> تساعد في أعمال البيت والرعاية اليومية.</li>
<li>اسأل <strong>البلدية</strong> عن منحة لمقدّمي الرعاية أو دعم آخر لهم. وفي والونيا وبروكسل اسأل أيضًا عن الوضع الرسمي لـ<em>aidant proche</em> (مقدّم الرعاية من الأقارب).</li>
</ul>

<h2>5. لتلتقط أنفاسك</h2>
<ul>
<li><strong>الرعاية النهارية</strong> (مركز رعاية نهارية): يذهب قريبك يومًا أو أكثر في الأسبوع إلى مكان فيه أنشطة ورعاية.</li>
<li><strong>الإقامة القصيرة</strong> في دار رعاية: بضعة أيام أو أسابيع، مثلًا أثناء عطلتك أو عندما تمرض أنت.</li>
<li><strong>Baluchon Alzheimer Belgique</strong> يوفّر الاستراحة في البيت: شخص يتولّى الرعاية في بيت قريبك مع احترام عاداته، مثلًا إذا سافرت بضعة أيام.</li>
<li>كما يمكن للمتطوعين وخدمات المرافقة أن يمنحوك بضع ساعات من الراحة. وفي والونيا وبروكسل تدعم جمعيات <strong>Aidants Proches</strong> مقدّمي الرعاية من الأقارب.</li>
</ul>
<p>قبول المساعدة ليس فشلًا. إنه ما يجعلك قادرًا على الصمود مدة أطول. اقرأ أيضًا <a href=\"carer-looking-after-yourself.html\">الاعتناء بنفسك كمقدّم رعاية</a>.</p>
""",
            "doctor": "<p>للأسئلة الطبية، <strong>طبيب الأسرة</strong> هو خطوتك الأولى. خارج أوقات العمل: <strong>مركز الحراسة الطبية</strong> عبر <a href=\"tel:1733\"><bdi>1733</bdi></a>. عند خطر على الحياة: <a href=\"tel:112\"><bdi>112</bdi></a>.</p>",
            "app": "<p>في Dear Larbi تجد خطوط المساعدة المهمة لبلدك دائمًا تحت <strong>المساعدة</strong>. وفي قسم <strong>العائلة</strong> تجمع أرقام طبيب الأسرة والتمريض المنزلي والرعاية النهارية حتى تكون عند الجميع. وبخاصية «اطلب المساعدة» ترسل إلى العائلة طلبًا محددًا.</p>",
        },
    },
    # ------------------------------------------------------------------ 8
    "carer": {
        "en": {
            "slug": "carer-looking-after-yourself",
            "title": "Looking after yourself as a dementia carer",
            "short": "Looking after yourself",
            "desc": "Caring for someone with dementia is hard. Why looking after yourself is not a luxury, signs that it is becoming too much, and small and big ways to catch your breath.",
            "seo_title": "Dementia carer: looking after yourself | Dear Larbi",
            "seo_desc": "Caring for someone with dementia is hard. Why self-care is not a luxury, signs that it is becoming too much, and ways to catch your breath.",
            "lead": "It's like on a plane: first your own oxygen mask, then the other person's. If you forget yourself, you can't keep going.",
            "quick": [
                "Looking after yourself is not selfish: you can only care well if you stay on your feet.",
                "All feelings are allowed: sadness, anger, guilt, grieving while the other person is still here.",
                "Share the care: make a rota with family and friends, also for the housework.",
                "Take breaks, even small ones: a walk, a phone call, an hour for yourself.",
                "See your own GP if you have trouble sleeping, low mood or physical complaints.",
            ],
            "body": """
<h2>Why this matters so much</h2>
<p>Caring for someone with dementia can become a 24-hour-a-day role, physically and emotionally. Many carers combine it with work, children or their own health. If you stay physically and emotionally healthy, you can also care better for your loved one, and your relationship stays stronger.</p>

<h2>Signs that it is becoming too much</h2>
<ul>
<li>You sleep badly or are tired all the time.</li>
<li>You get irritated more quickly, or you cry more often.</li>
<li>You no longer see friends and don't feel like doing anything.</li>
<li>You ignore your own complaints: headaches, back pain, low mood.</li>
<li>You think: \"If I stop, everything falls apart.\"</li>
</ul>
<p>Does this sound familiar? Then it is time to ask for help. Not later: now.</p>

<h2>What helps</h2>
<ol>
<li><strong>Talk about it</strong> with family, friends or other carers. A dementia family group or Alzheimer Café can give a great deal of support.</li>
<li><strong>Share the care.</strong> Make a rota with the family, also for cooking, shopping and cleaning. Ask concretely: \"Can you do Tuesday from 2 to 5 pm?\"</li>
<li><strong>Take regular breaks</strong>: day care or a short stay for your loved one, or someone who takes over for a few hours.</li>
<li><strong>Small moments count</strong>: a walk, music, a phone or video call with a friend at a set time, relaxation exercises.</li>
<li><strong>Look after your body</strong>: regular meals, movement, a regular sleep rhythm where possible.</li>
<li><strong>See your own GP</strong> if you have complaints. Say that you are a carer: that helps you get the right support.</li>
<li><strong>Enjoy together</strong> what is still possible: old photos, music, holding hands.</li>
</ol>

<h2>Grieving while the other person is still here</h2>
<p>Dementia changes a person step by step. Many carers grieve long before the goodbye: for conversations that are no longer possible, for the father or mother you knew. That feeling is normal and has its place. After the death, support remains important too, and the dementia helplines are still there for you then.</p>
""",
            "doctor": "<p>See your <strong>own GP</strong> if you are sleeping badly, feeling low, or keep ignoring physical complaints. Are you having thoughts of harming yourself? In Belgium call the <strong>Zelfmoordlijn</strong> on <a href=\"tel:1813\">1813</a> (Dutch) or the <strong>Centre de Prévention du Suicide</strong> on <a href=\"tel:080032123\">0800&nbsp;32&nbsp;123</a> (French) or, in immediate danger, <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Dear Larbi has a section <strong>for you</strong> as a carer: asking the family for help with a ready-made message, an emergency plan for if you can't carry on, and support after the loss too. In <strong>Family</strong> you see who does what, so not everything falls on you.</p>",
        },
        "ar": {
            "slug": "carer-looking-after-yourself",
            "title": "الاعتناء بنفسك كمقدّم رعاية لمصاب بالخرف",
            "short": "الاعتناء بنفسك",
            "desc": "رعاية شخص مصاب بالخرف أمر شاق. لماذا الاعتناء بنفسك ليس ترفًا، وعلامات أن الحمل أصبح ثقيلًا، وطرق صغيرة وكبيرة لتلتقط أنفاسك.",
            "seo_title": "مقدّم الرعاية: الاعتناء بنفسك | Dear Larbi",
            "seo_desc": "رعاية شخص مصاب بالخرف أمر شاق. لماذا الاعتناء بنفسك ليس ترفًا، وعلامات أن الحمل أصبح ثقيلًا، وطرق لتلتقط أنفاسك.",
            "lead": "الأمر كما في الطائرة: قناع الأكسجين الخاص بك أولًا، ثم قناع الآخر. من ينسى نفسه لا يستطيع الصمود.",
            "quick": [
                "الاعتناء بنفسك ليس أنانية: لا تستطيع أن ترعى جيدًا إلا إذا بقيت أنت واقفًا على قدميك.",
                "كل المشاعر مسموح بها: الحزن، والغضب، والذنب، والحداد بينما الآخر ما زال حاضرًا.",
                "وزّع الرعاية: اعمل جدولًا مع العائلة والأصدقاء، وكذلك لأعمال البيت.",
                "خذ فترات راحة، ولو صغيرة: نزهة، أو مكالمة، أو ساعة لنفسك.",
                "اذهب إلى طبيبك أنت عند الأرق أو الحزن أو الشكاوى الجسدية.",
            ],
            "body": """
<h2>لماذا هذا مهم إلى هذا الحد</h2>
<p>قد تصبح رعاية شخص مصاب بالخرف مهمة على مدار 24 ساعة في اليوم، جسديًا وعاطفيًا. ويجمع كثير من مقدّمي الرعاية بينها وبين العمل أو الأطفال أو صحتهم الخاصة. فإذا بقيت بصحة جيدة جسديًا وعاطفيًا، استطعت أن ترعى قريبك بشكل أفضل، وبقيت علاقتكما أقوى.</p>

<h2>علامات أن الحمل أصبح ثقيلًا</h2>
<ul>
<li>تنام بشكل سيئ أو تشعر بالتعب طوال الوقت.</li>
<li>تنزعج بسرعة أكبر، أو تبكي أكثر.</li>
<li>لم تعد ترى أصدقاءك ولا رغبة لك في أي شيء.</li>
<li>تتجاهل شكاواك أنت: صداع، أو ألم في الظهر، أو حزن.</li>
<li>تفكر: «إذا توقفت، سينهار كل شيء».</li>
</ul>
<p>هل تعرف هذه العلامات في نفسك؟ إذن حان وقت طلب المساعدة. ليس لاحقًا: الآن.</p>

<h2>ما الذي يساعد</h2>
<ol>
<li><strong>تحدّث عن الأمر</strong> مع العائلة أو الأصدقاء أو مقدّمي رعاية آخرين. مجموعة عائلية للخرف أو مقهى ألزهايمر قد يمنحك دعمًا كبيرًا.</li>
<li><strong>وزّع الرعاية.</strong> اعمل جدولًا مع العائلة، وكذلك للطبخ والتسوّق والتنظيف. واطلب بشكل محدد: «هل تستطيع يوم الثلاثاء من الثانية إلى الخامسة بعد الظهر؟»</li>
<li><strong>خذ فترات راحة منتظمة</strong>: رعاية نهارية أو إقامة قصيرة لقريبك، أو شخص يتولّى الأمر بضع ساعات.</li>
<li><strong>اللحظات الصغيرة لها قيمة</strong>: نزهة، أو موسيقى، أو مكالمة هاتفية أو بالفيديو مع صديق في وقت ثابت، أو تمارين استرخاء.</li>
<li><strong>اعتنِ بجسدك</strong>: وجبات منتظمة، وحركة، وإيقاع نوم ثابت قدر الإمكان.</li>
<li><strong>اذهب إلى طبيبك أنت</strong> إذا كانت لديك شكاوى. وقل إنك مقدّم رعاية: فهذا يساعدك على الحصول على الدعم المناسب.</li>
<li><strong>استمتعا معًا</strong> بما ما زال ممكنًا: صور قديمة، وموسيقى، وإمساك اليد.</li>
</ol>

<h2>الحداد بينما الآخر ما زال حاضرًا</h2>
<p>يغيّر الخرف الإنسان خطوة بخطوة. وكثير من مقدّمي الرعاية يحزنون قبل الوداع بزمن طويل: على أحاديث لم تعد ممكنة، وعلى الأب أو الأم الذي عرفوه. هذا الشعور طبيعي وله مكانه. وبعد الوفاة يبقى الدعم مهمًا أيضًا، وتبقى خطوط المساعدة الخاصة بالخرف إلى جانبك حينها كذلك.</p>
""",
            "doctor": "<p>اذهب إلى <strong>طبيبك أنت</strong> إذا كنت تنام بشكل سيئ، أو تشعر بالحزن، أو تواصل تجاهل شكاوى جسدية. هل تراودك أفكار بإيذاء نفسك؟ في بلجيكا اتصل بـ<strong>Zelfmoordlijn</strong> على <a href=\"tel:1813\"><bdi>1813</bdi></a> (بالهولندية) أو بـ<strong>Centre de Prévention du Suicide</strong> على <a href=\"tel:080032123\"><bdi>0800&nbsp;32&nbsp;123</bdi></a> (بالفرنسية)، أو عند الخطر المباشر بـ<a href=\"tel:112\"><bdi>112</bdi></a>.</p>",
            "app": "<p>في Dear Larbi قسم <strong>خاص بك</strong> كمقدّم رعاية: طلب المساعدة من العائلة برسالة جاهزة، وخطة طوارئ إذا لم تعد قادرًا على الاستمرار، ودعم بعد الفقد أيضًا. وفي قسم <strong>العائلة</strong> ترى من يفعل ماذا، حتى لا يقع كل شيء عليك.</p>",
        },
    },
}
