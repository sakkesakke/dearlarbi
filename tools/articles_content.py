"""Content of the Dear Larbi guides (NL and FR).

Each article: slug per language, title, description, lead, quick answer, body (HTML),
"call the doctor" box, how the app helps, and sources. Written from the sources listed;
plain language, no dosing advice, never "change medicines yourself".
"""

SRC = {
    "as_hall": ("Alzheimer's Society — Hallucinations and dementia", "https://www.alzheimers.org.uk/about-dementia/symptoms-and-diagnosis/hallucinations"),
    "lbs_hall": ("Lewy Body Society / Dementia UK — Managing hallucinations and visual perception in Lewy body dementia (PDF)", "https://www.dementiauk.org/wp-content/uploads/2022/09/Managing-hallucinations-visual-perceptual-changes-Lewy-Body-Society.pdf"),
    "as_dlb": ("Alzheimer's Society — Treatment and support for dementia with Lewy bodies", "https://www.alzheimers.org.uk/about-dementia/types-dementia/dementia-with-lewy-bodies-treatments"),
    "nhs_dlb": ("NHS — Dementia with Lewy bodies: treatment", "https://www.nhs.uk/conditions/dementia-with-lewy-bodies/treatment/"),
    "nice_ap": ("GPnotebook — NICE guidance: antipsychotics and Lewy body dementia", "https://gpnotebook.com/pages/neurology/lewybody-dementia-and-antipsychotic-drugs"),
    "nice_qs": ("NICE QS184 — Quality statement 6: managing distress", "https://www.nice.org.uk/guidance/qs184/chapter/Quality-statement-6-Managing-distress"),
    "nhs_beh": ("NHS — Coping with dementia behaviour changes", "https://www.nhs.uk/conditions/dementia/living-with-dementia/behaviour/"),
    "da_agit": ("Dementia Australia — Agitation and aggression", "https://www.dementia.org.au/living-dementia/mood-and-behaviour-changes/agitation-and-aggression"),
    "da_del": ("Dementia Australia — Delirium", "https://www.dementia.org.au/living-dementia/mood-and-behaviour-changes/delirium"),
    "as_wash1": ("Alzheimer's Society — When a person with dementia doesn't want to change their clothes or wash", "https://www.alzheimers.org.uk/get-support/daily-living/washing-changing-refusal"),
    "as_wash2": ("Alzheimer's Society — How to support a person with dementia to wash, bathe and shower", "https://www.alzheimers.org.uk/get-support/daily-living/washing-bathing-showering-tips"),
    "aa_bath": ("Alzheimer's Association — Bathing (tip sheet, PDF)", "https://www.alz.org/media/Documents/alzheimers-dementia-bathing-ts.pdf"),
    "asc_bath": ("Alzheimer Society of Canada — Bathing", "https://alzheimer.ca/en/Home/Living-with-dementia/Day-to-day-living/Personal-care/Bathing"),
}

HELP = {
    "nl": "<p>Heb je nood aan een luisterend oor? In Vlaanderen kun je elke dag gratis bellen naar de <strong>Dementielijn van Alzheimer Liga Vlaanderen: <a href=\"tel:080088100\">0800&nbsp;88&nbsp;100</a></strong>. In Nederland: de DementieLijn van Alzheimer Nederland, <a href=\"tel:08005088\">0800&nbsp;5088</a>. Bij levensgevaar: <a href=\"tel:112\">112</a>.</p>",
    "fr": "<p>Besoin d'écoute ? En Belgique francophone, la <strong>Ligue Alzheimer</strong> répond gratuitement au <a href=\"tel:080015225\">0800&nbsp;15&nbsp;225</a>. En cas de danger : <a href=\"tel:112\">112</a>.</p>",
}

ARTICLES = [
    # ------------------------------------------------------------------ 1
    {
        "id": "hallucinations",
        "sources": ["as_hall", "lbs_hall", "as_dlb", "nhs_dlb"],
        "nl": {
            "slug": "hallucinaties-lewy-body-dementie",
            "title": "Hallucinaties bij Lewy body dementie: wat kun je doen?",
            "short": "Hallucinaties bij Lewy body dementie",
            "desc": "Ziet je naaste mensen of dieren die er niet zijn? Waarom hallucinaties bij Lewy body dementie zo vaak voorkomen, hoe je rustig reageert en wanneer je de arts belt.",
            "lead": "Je vader zegt dat er kinderen in de kamer spelen. Je moeder ziet een hond onder de tafel. Voor hen is het echt. Zo ga je er rustig en veilig mee om.",
            "quick": [
                "Blijf kalm en ga niet in discussie: voor je naaste is wat hij ziet echt.",
                "Erken het gevoel en stel gerust: \"Ik zie het niet, maar ik ben bij je.\"",
                "Kijk naar licht, schaduwen, spiegels en de bril.",
                "Vertel het aan de arts, zeker als het nieuw is of plots erger wordt.",
                "Start, stop of wijzig nooit zelf een medicijn.",
            ],
            "body": """
<h2>Waarom komt dit zo vaak voor?</h2>
<p>Bij Lewy body dementie raken de delen van de hersenen beschadigd die helpen begrijpen wat we zien. Daardoor krijgen ongeveer 7 op de 10 mensen met deze vorm van dementie ooit levendige, gedetailleerde hallucinaties: vaak mensen, kinderen of dieren. Ze komen vaker voor in de late namiddag, 's avonds en 's nachts.</p>
<p>Niet alles is een hallucinatie. Soms <em>vergist</em> iemand zich: een jas aan de kapstok lijkt een persoon, een patroon op het tapijt lijkt te bewegen. Soms denkt iemand dat een bekende vervangen is door een bedrieger. Ook dat hoort bij de ziekte.</p>

<h2>Hoe reageer je op het moment zelf?</h2>
<ol>
<li><strong>Blijf rustig.</strong> Praat zacht en traag. Je kalmte werkt geruststellend.</li>
<li><strong>Discussieer niet.</strong> Zeggen dat het niet echt is, helpt zelden. Erken liever het gevoel: \"Ik zie het niet, maar ik begrijp dat je schrikt.\"</li>
<li><strong>Stoort het niet? Dan hoeft er niets te gebeuren.</strong> Sommige mensen vinden hun hallucinaties niet erg, of zelfs gezellig.</li>
<li><strong>Bied afleiding</strong>: ga samen naar een andere kamer, zet vertrouwde muziek op, geef iets te drinken.</li>
<li><strong>Raak zacht aan</strong> als je weet dat je naaste dat fijn vindt: een hand op de arm kan veiligheid geven.</li>
</ol>

<h2>Wat kun je in huis aanpassen?</h2>
<ul>
<li><strong>Goed licht</strong>, vooral bij valavond. Doe de lichten aan voor het donker wordt en sluit de gordijnen.</li>
<li><strong>Minder schaduwen en spiegelingen</strong>: dek een spiegel af of zet een glanzend voorwerp weg als dat angst geeft.</li>
<li><strong>Rustige vlakken</strong>: drukke patronen op behang, tapijt of gordijnen kunnen \"bewegen\".</li>
<li><strong>Bril en hoortoestel laten nakijken</strong>: slechter zien of horen maakt vergissingen waarschijnlijker.</li>
</ul>

<h2>En medicijnen?</h2>
<p>Vertel de arts wat je ziet: wanneer, hoe vaak, en of het angst geeft. De arts kan nagaan of een medicijn de hallucinaties erger maakt. Middelen tegen de bewegingsklachten (zoals levodopa) kunnen dat soms doen. Bepaalde middelen tegen dementie (zogenaamde cholinesteraseremmers, zoals donepezil of rivastigmine) helpen bij een deel van de mensen ook tegen hallucinaties.</p>
<p><strong>Belangrijk:</strong> middelen tegen psychose (antipsychotica) kunnen bij Lewy body dementie heel heftige bijwerkingen geven. Lees daarover <a href=\"medicijnen-lewy-body-dementie.html\">ons artikel over medicijnen bij Lewy body dementie</a>.</p>
""",
            "doctor": "<p>Bel <strong>dezelfde dag</strong> de huisarts als de hallucinaties <strong>plots</strong> beginnen of plots erger worden, zeker samen met meer verwardheid, sufheid, koorts of minder drinken. Dat kan wijzen op een <strong>delier</strong> (een plotse verwardheid door bijvoorbeeld een infectie, uitdroging, verstopping, pijn of een medicijn). Dat is dringend. Bij gevaar: bel <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>In Dear Larbi vind je onder <strong>\"Wat nu?\"</strong> stap voor stap wat je doet bij hallucinaties. Met het <strong>dagboek</strong> noteer je in een paar tikken wanneer het gebeurt, zodat je de arts een duidelijk beeld kunt geven. En de <strong>alarmkaart</strong> waarschuwt hulpverleners bij Lewy body dementie voor gevaarlijke antipsychotica.</p>",
        },
        "fr": {
            "slug": "hallucinations-demence-corps-de-lewy",
            "title": "Hallucinations et démence à corps de Lewy : que faire ?",
            "short": "Hallucinations et corps de Lewy",
            "desc": "Votre proche voit des personnes ou des animaux qui ne sont pas là ? Pourquoi les hallucinations sont si fréquentes dans la démence à corps de Lewy, comment réagir calmement et quand appeler le médecin.",
            "lead": "Votre père dit que des enfants jouent dans la pièce. Votre mère voit un chien sous la table. Pour eux, c'est réel. Voici comment réagir avec calme et en sécurité.",
            "quick": [
                "Restez calme et ne discutez pas : pour votre proche, ce qu'il voit est réel.",
                "Reconnaissez l'émotion et rassurez : « Je ne le vois pas, mais je suis là. »",
                "Vérifiez la lumière, les ombres, les miroirs et les lunettes.",
                "Parlez-en au médecin, surtout si c'est nouveau ou si cela s'aggrave soudainement.",
                "Ne commencez, n'arrêtez et ne modifiez jamais un médicament vous-même.",
            ],
            "body": """
<h2>Pourquoi est-ce si fréquent ?</h2>
<p>Dans la démence à corps de Lewy, les zones du cerveau qui nous aident à interpréter ce que nous voyons sont touchées. Environ 7 personnes sur 10 atteintes de cette forme de démence auront un jour des hallucinations visuelles vives et détaillées : souvent des personnes, des enfants ou des animaux. Elles surviennent plus souvent en fin d'après-midi, le soir et la nuit.</p>
<p>Tout n'est pas une hallucination. Parfois, la personne <em>se trompe</em> : un manteau au portemanteau ressemble à quelqu'un, un motif du tapis semble bouger. Parfois, elle croit qu'un proche a été remplacé par un imposteur. Cela fait aussi partie de la maladie.</p>

<h2>Comment réagir sur le moment ?</h2>
<ol>
<li><strong>Restez calme.</strong> Parlez doucement et lentement. Votre calme rassure.</li>
<li><strong>Ne discutez pas.</strong> Dire que ce n'est pas réel aide rarement. Reconnaissez plutôt l'émotion : « Je ne le vois pas, mais je comprends que tu aies peur. »</li>
<li><strong>Cela ne dérange pas ? Alors rien ne presse.</strong> Certaines personnes ne sont pas gênées par leurs hallucinations, voire les trouvent agréables.</li>
<li><strong>Proposez une diversion</strong> : changez de pièce ensemble, mettez une musique familière, offrez à boire.</li>
<li><strong>Un contact doux</strong>, si votre proche l'apprécie : une main sur le bras peut rassurer.</li>
</ol>

<h2>Que pouvez-vous adapter à la maison ?</h2>
<ul>
<li><strong>Un bon éclairage</strong>, surtout à la tombée du jour. Allumez avant qu'il fasse sombre et fermez les rideaux.</li>
<li><strong>Moins d'ombres et de reflets</strong> : couvrez un miroir ou retirez un objet brillant s'il fait peur.</li>
<li><strong>Des surfaces calmes</strong> : les motifs chargés sur le papier peint, le tapis ou les rideaux peuvent « bouger ».</li>
<li><strong>Faites contrôler les lunettes et l'appareil auditif</strong> : mal voir ou mal entendre rend les erreurs plus probables.</li>
</ul>

<h2>Et les médicaments ?</h2>
<p>Décrivez au médecin ce que vous observez : quand, à quelle fréquence, et si cela fait peur. Le médecin peut vérifier si un médicament aggrave les hallucinations. Les traitements des troubles moteurs (comme la lévodopa) peuvent parfois le faire. Certains médicaments contre la démence (les inhibiteurs de la cholinestérase, comme le donépézil ou la rivastigmine) aident aussi une partie des personnes contre les hallucinations.</p>
<p><strong>Important :</strong> les antipsychotiques peuvent provoquer des réactions très graves dans la démence à corps de Lewy. Lisez <a href=\"medicaments-demence-corps-de-lewy.html\">notre article sur les médicaments et la démence à corps de Lewy</a>.</p>
""",
            "doctor": "<p>Appelez le médecin traitant <strong>le jour même</strong> si les hallucinations commencent <strong>soudainement</strong> ou s'aggravent d'un coup, surtout avec plus de confusion, de somnolence, de la fièvre ou si la personne boit moins. Cela peut être un <strong>delirium</strong> (une confusion soudaine due par exemple à une infection, une déshydratation, une constipation, une douleur ou un médicament). C'est urgent. En cas de danger : appelez le <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Dans Dear Larbi, la rubrique <strong>« Que faire ? »</strong> vous guide pas à pas face aux hallucinations. Le <strong>journal</strong> vous permet de noter en quelques gestes quand elles surviennent, pour donner au médecin une image claire. Et la <strong>carte d'alerte</strong> avertit les soignants des antipsychotiques dangereux en cas de démence à corps de Lewy.</p>",
        },
    },
    # ------------------------------------------------------------------ 2
    {
        "id": "medicines",
        "sources": ["nice_ap", "lbs_hall", "as_dlb", "nhs_dlb"],
        "nl": {
            "slug": "medicijnen-lewy-body-dementie",
            "title": "Lewy body dementie en medicijnen: waarom antipsychotica gevaarlijk kunnen zijn",
            "short": "Medicijnen bij Lewy body dementie",
            "desc": "Mensen met Lewy body dementie kunnen heftig reageren op antipsychotica zoals haloperidol. Wat je als familie moet weten, waarop je let en hoe je je naaste beschermt, ook in het ziekenhuis.",
            "lead": "Dit is misschien het belangrijkste wat een familie over Lewy body dementie moet weten. Het kan een ziekenhuisopname veiliger maken.",
            "quick": [
                "Mensen met Lewy body dementie (en Parkinsondementie) kunnen heel heftig reageren op antipsychotica.",
                "Zeg bij elke arts, apotheek, spoeddienst en ziekenhuis: \"Het gaat om Lewy body dementie.\"",
                "Draag een kaart met de diagnose en de medicijnen bij je.",
                "Merk je na een nieuw medicijn plots stijfheid, sufheid of meer verwardheid? Bel meteen de arts.",
                "Stop of wijzig nooit zelf een medicijn: bespreek alles met de arts.",
            ],
            "body": """
<h2>Wat zijn antipsychotica?</h2>
<p>Antipsychotica zijn medicijnen tegen psychose, hallucinaties of zware onrust. Je kent ze misschien als haloperidol, maar er bestaan er veel. Bij mensen met dementie worden ze soms voorgeschreven bij hallucinaties, achterdocht of agressie.</p>

<h2>Waarom zijn ze bij Lewy body dementie zo riskant?</h2>
<p>De Britse richtlijn (NICE) waarschuwt dat antipsychotica bij Lewy body dementie en Parkinsondementie de bewegingsklachten kunnen verergeren, en soms een <strong>ernstige overgevoeligheidsreactie</strong> geven. Volgens de Lewy Body Society reageert ongeveer de helft van de mensen met Lewy body dementie slecht op deze middelen.</p>
<p>Ook in het algemeen zijn antipsychotica bij dementie geen onschuldige middelen: ze helpen niet bij iedereen en verhogen bij mensen met dementie het risico op een beroerte en op overlijden. Daarom raden richtlijnen aan ze alleen in uitzonderlijke situaties te gebruiken, in de laagste dosis, zo kort mogelijk, en regelmatig opnieuw te bekijken of ze nog nodig zijn.</p>

<h2>Waarom het ziekenhuis een risico kan zijn</h2>
<p>Bij een spoedopname of in het ziekenhuis wordt iemand die verward of onrustig is, soms snel een kalmerend middel gegeven. Het personeel weet niet altijd dat het om Lewy body dementie gaat. Daarom:</p>
<ul>
<li>Zeg het <strong>bij elk contact</strong> en vraag dat het in het dossier komt.</li>
<li>Draag een <strong>alarmkaart</strong> met de diagnose, de medicijnen en de naam van de arts.</li>
<li>Vraag bij elk nieuw kalmerend middel: <em>\"Is dit veilig bij Lewy body dementie?\"</em></li>
</ul>

<h2>Waarop let je na een nieuw medicijn?</h2>
<p>Bel meteen de arts, of bij gevaar <a href=\"tel:112\">112</a>, als je naaste na een nieuw medicijn plots:</p>
<ul>
<li>veel stijver wordt of veel slechter stapt of vaker valt;</li>
<li>veel suffer of juist veel verwarder wordt;</li>
<li>moeilijker slikt, koorts krijgt of erg ziek lijkt.</li>
</ul>

<h2>Wat kan de arts wél doen?</h2>
<ul>
<li><strong>Eerst zoeken naar een oorzaak</strong>: pijn, een infectie, verstopping, uitdroging of een delier kunnen hallucinaties en onrust uitlokken.</li>
<li><strong>Aanpak zonder medicijnen</strong>: rust, licht, vaste structuur, geruststelling (zie <a href=\"hallucinaties-lewy-body-dementie.html\">hallucinaties</a> en <a href=\"onrust-agitatie-dementie.html\">onrust</a>).</li>
<li><strong>Middelen tegen dementie</strong> (cholinesteraseremmers zoals donepezil of rivastigmine) helpen bij een deel van de mensen ook bij hallucinaties.</li>
<li>Als een antipsychoticum toch nodig lijkt: laat dat beslissen door een specialist die Lewy body dementie kent, met nauwe opvolging.</li>
</ul>
<p>Vraag de apotheker ook om alle medicijnen samen na te kijken, inclusief vrij verkrijgbare slaap- of allergiemiddelen.</p>
""",
            "doctor": "<p>Zie je na een nieuw medicijn <strong>plotse stijfheid, sufheid, verwardheid, slikproblemen of koorts</strong>? Bel <strong>meteen</strong> de arts. Bij gevaar: <a href=\"tel:112\">112</a>. Neem de medicijnlijst mee.</p>",
            "app": "<p>Kies in Dear Larbi \"Lewy body dementie\" en de <strong>alarmkaart</strong> toont automatisch een duidelijke waarschuwing voor antipsychotica, samen met de diagnose, medicijnen en contacten, met een QR-code. In <strong>Medicijnen</strong> houdt de hele familie dezelfde lijst bij, zodat je die bij elke arts kunt tonen.</p>",
        },
        "fr": {
            "slug": "medicaments-demence-corps-de-lewy",
            "title": "Démence à corps de Lewy et médicaments : pourquoi les antipsychotiques peuvent être dangereux",
            "short": "Médicaments et corps de Lewy",
            "desc": "Les personnes atteintes de démence à corps de Lewy peuvent réagir très fortement aux antipsychotiques comme l'halopéridol. Ce que la famille doit savoir, à quoi faire attention et comment protéger votre proche, aussi à l'hôpital.",
            "lead": "C'est peut-être la chose la plus importante qu'une famille doit savoir sur la démence à corps de Lewy. Elle peut rendre une hospitalisation plus sûre.",
            "quick": [
                "Les personnes atteintes de démence à corps de Lewy (et de démence parkinsonienne) peuvent réagir très fortement aux antipsychotiques.",
                "Dites à chaque médecin, pharmacien, service d'urgence et hôpital : « Il s'agit d'une démence à corps de Lewy. »",
                "Gardez sur vous une carte avec le diagnostic et les médicaments.",
                "Après un nouveau médicament, raideur, somnolence ou confusion soudaines ? Appelez immédiatement le médecin.",
                "N'arrêtez et ne modifiez jamais un médicament vous-même : parlez-en au médecin.",
            ],
            "body": """
<h2>Que sont les antipsychotiques ?</h2>
<p>Les antipsychotiques sont des médicaments contre la psychose, les hallucinations ou une forte agitation. Vous connaissez peut-être l'halopéridol, mais il en existe beaucoup. Chez les personnes atteintes de démence, ils sont parfois prescrits pour des hallucinations, de la méfiance ou de l'agressivité.</p>

<h2>Pourquoi sont-ils si risqués dans la démence à corps de Lewy ?</h2>
<p>La recommandation britannique (NICE) avertit que, dans la démence à corps de Lewy et la démence parkinsonienne, les antipsychotiques peuvent aggraver les troubles moteurs et provoquer parfois une <strong>réaction d'hypersensibilité grave</strong>. Selon la Lewy Body Society, environ la moitié des personnes atteintes de démence à corps de Lewy réagissent mal à ces médicaments.</p>
<p>Plus largement, les antipsychotiques ne sont pas anodins en cas de démence : ils n'aident pas tout le monde et augmentent le risque d'accident vasculaire cérébral et de décès. Les recommandations conseillent donc de ne les utiliser qu'exceptionnellement, à la dose la plus faible, le moins longtemps possible, et de réévaluer régulièrement s'ils sont encore nécessaires.</p>

<h2>Pourquoi l'hôpital peut être un risque</h2>
<p>Aux urgences ou à l'hôpital, une personne confuse ou agitée reçoit parfois rapidement un calmant. Le personnel ne sait pas toujours qu'il s'agit d'une démence à corps de Lewy. C'est pourquoi :</p>
<ul>
<li>Dites-le <strong>à chaque contact</strong> et demandez que ce soit noté dans le dossier.</li>
<li>Gardez sur vous une <strong>carte d'urgence</strong> avec le diagnostic, les médicaments et le nom du médecin.</li>
<li>Pour chaque nouveau calmant, demandez : <em>« Est-ce sûr en cas de démence à corps de Lewy ? »</em></li>
</ul>

<h2>À quoi faire attention après un nouveau médicament ?</h2>
<p>Appelez immédiatement le médecin, ou le <a href=\"tel:112\">112</a> en cas de danger, si après un nouveau médicament votre proche soudain :</p>
<ul>
<li>devient beaucoup plus raide, marche beaucoup moins bien ou tombe plus souvent ;</li>
<li>devient beaucoup plus somnolent ou au contraire beaucoup plus confus ;</li>
<li>avale plus difficilement, a de la fièvre ou semble très malade.</li>
</ul>

<h2>Que peut faire le médecin ?</h2>
<ul>
<li><strong>Chercher d'abord une cause</strong> : douleur, infection, constipation, déshydratation ou delirium peuvent provoquer hallucinations et agitation.</li>
<li><strong>Une approche sans médicaments</strong> : calme, lumière, routine, réassurance (voir <a href=\"hallucinations-demence-corps-de-lewy.html\">hallucinations</a> et <a href=\"agitation-demence.html\">agitation</a>).</li>
<li><strong>Les médicaments contre la démence</strong> (inhibiteurs de la cholinestérase comme le donépézil ou la rivastigmine) aident aussi une partie des personnes contre les hallucinations.</li>
<li>Si un antipsychotique semble malgré tout nécessaire : la décision revient à un spécialiste qui connaît la démence à corps de Lewy, avec un suivi étroit.</li>
</ul>
<p>Demandez aussi au pharmacien de vérifier l'ensemble des médicaments, y compris les somnifères ou antiallergiques en vente libre.</p>
""",
            "doctor": "<p>Après un nouveau médicament, <strong>raideur, somnolence, confusion soudaines, troubles de la déglutition ou fièvre</strong> ? Appelez <strong>immédiatement</strong> le médecin. En cas de danger : <a href=\"tel:112\">112</a>. Prenez la liste des médicaments.</p>",
            "app": "<p>Choisissez « démence à corps de Lewy » dans Dear Larbi et la <strong>carte d'alerte</strong> affiche automatiquement un avertissement clair sur les antipsychotiques, avec le diagnostic, les médicaments et les contacts, et un code QR. Dans <strong>Médicaments</strong>, toute la famille tient la même liste, à montrer à chaque médecin.</p>",
        },
    },
    # ------------------------------------------------------------------ 3
    {
        "id": "agitation",
        "sources": ["nice_qs", "nhs_beh", "da_agit", "da_del"],
        "nl": {
            "slug": "onrust-agitatie-dementie",
            "title": "Onrust en agressie bij dementie: zoek eerst de oorzaak",
            "short": "Onrust en agressie bij dementie",
            "desc": "Je naaste met dementie is plots onrustig, boos of agressief? Vaak zit er pijn, een infectie, lawaai of verveling achter. Hoe je de oorzaak vindt, wat helpt op het moment zelf en wanneer je de arts belt.",
            "lead": "Onrust is vaak een boodschap. Wie niet meer kan zeggen dat hij pijn heeft, dorst heeft of zich niet goed voelt, laat het op een andere manier merken.",
            "quick": [
                "Zoek eerst de oorzaak: pijn, infectie, verstopping, dorst, moeheid, lawaai, verveling.",
                "Plotse verandering in gedrag? Bel dezelfde dag de huisarts: het kan een delier zijn.",
                "Blijf kalm, spreek kort en rustig, en ga niet in discussie.",
                "Noteer wanneer het gebeurt: zo vind je patronen.",
                "Medicijnen pas als oorzaken zijn nagekeken, en bij Lewy body dementie extra voorzichtig.",
            ],
            "body": """
<h2>Waarom wordt iemand met dementie onrustig?</h2>
<p>Iemand met dementie doet niet expres moeilijk. Onrust, roepen, ijsberen of agressie hebben bijna altijd een reden, ook als die niet meteen zichtbaar is. Zorgrichtlijnen raden daarom aan om <strong>eerst naar oorzaken te zoeken</strong> voor er een behandeling start. Veelvoorkomende oorzaken:</p>
<ul>
<li><strong>Lichaam</strong>: pijn, een infectie (bijvoorbeeld van de blaas), verstopping, honger of dorst, moeheid of slecht slapen, bijwerkingen van medicijnen.</li>
<li><strong>Zintuigen</strong>: slecht zien of horen, hallucinaties.</li>
<li><strong>Omgeving</strong>: te veel lawaai of mensen, te warm of te koud, een onbekende plek.</li>
<li><strong>Gevoel en contact</strong>: angst, verveling, zich niet begrepen voelen, een taak die te moeilijk is, zich opgejaagd voelen.</li>
</ul>

<h2>Een delier herkennen</h2>
<p>Een <strong>delier</strong> is een plotse, sterke verwardheid. Het komt vaak voor bij mensen met dementie, maar is moeilijk te herkennen omdat het op dementie lijkt. Let op als iemand <strong>in uren of dagen</strong> verandert: veel verwarder, minder aandacht, onrustig of juist heel suf, hallucinaties, anders slapen of eten. Mogelijke oorzaken zijn een infectie, uitdroging, verstopping, pijn of een medicijn. Een delier vraagt <strong>dezelfde dag</strong> een arts.</p>

<h2>Wat helpt op het moment zelf?</h2>
<ol>
<li><strong>Blijf zelf rustig</strong>: zacht praten, korte zinnen, niet discussiëren of corrigeren.</li>
<li><strong>Geef ruimte</strong>: ga niet te dicht staan, laat iemand even stappen als dat kan.</li>
<li><strong>Erken het gevoel</strong>: \"Je bent boos, dat zie ik. Ik ben hier.\"</li>
<li><strong>Verminder prikkels</strong>: tv of radio uit, minder mensen in de kamer.</li>
<li><strong>Bied iets vertrouwds</strong>: muziek uit hun jeugd, iets te drinken, een rustige wandeling.</li>
<li><strong>Zorg voor veiligheid</strong>: zet gevaarlijke voorwerpen weg en ga zelf weg als je je onveilig voelt.</li>
</ol>

<h2>Onrust voorkomen</h2>
<ul>
<li><strong>Zoek patronen</strong>: gebeurt het altijd op hetzelfde uur, bij het wassen, als er bezoek is?</li>
<li><strong>Vaste dagstructuur</strong> met rust en activiteit afgewisseld.</li>
<li><strong>Daglicht en beweging</strong> overdag helpen voor een betere nachtrust.</li>
<li><strong>Minder koffie</strong> en andere cafeïne, zeker in de namiddag.</li>
<li><strong>Bezigheden die passen</strong>: iets wat iemand nog kan en graag doet, geeft rust.</li>
</ul>

<h2>En medicijnen?</h2>
<p>Pas als oorzaken zoals pijn, infectie en de omgeving zijn nagekeken, kan een arts kalmerende medicijnen overwegen. Antipsychotica zijn bij dementie alleen voor uitzonderlijke situaties, en bij Lewy body dementie of Parkinsondementie extra riskant. Lees daarover <a href=\"medicijnen-lewy-body-dementie.html\">ons artikel over medicijnen bij Lewy body dementie</a>.</p>
<p>En vergeet jezelf niet. Onrust en agressie zijn zwaar om mee te maken. Het is niet persoonlijk bedoeld, en hulp vragen is sterk, niet zwak.</p>
""",
            "doctor": "<p>Bel <strong>dezelfde dag</strong> de huisarts bij een <strong>plotse</strong> verandering in gedrag of verwardheid, zeker met koorts, pijn, minder drinken, niet plassen of sufheid. Bij gevaar voor je naaste of voor jezelf: <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>In Dear Larbi gaat <strong>\"Wat nu?\"</strong> bij onrust eerst na of het om pijn, een infectie of medicijnen kan gaan. Het <strong>dagboek</strong> toont patronen over dagen en weken. En op het scherm <strong>Vandaag</strong> kan je naaste zelf op \"Ik voel me onrustig\" tikken voor een rustscherm dat meeademt.</p>",
        },
        "fr": {
            "slug": "agitation-demence",
            "title": "Agitation et agressivité dans la démence : chercher d'abord la cause",
            "short": "Agitation et agressivité",
            "desc": "Votre proche atteint de démence est soudain agité, en colère ou agressif ? Souvent, une douleur, une infection, le bruit ou l'ennui en sont la cause. Comment trouver la cause, que faire sur le moment et quand appeler le médecin.",
            "lead": "L'agitation est souvent un message. Quand on ne peut plus dire qu'on a mal, qu'on a soif ou qu'on ne se sent pas bien, on le montre autrement.",
            "quick": [
                "Cherchez d'abord la cause : douleur, infection, constipation, soif, fatigue, bruit, ennui.",
                "Changement soudain de comportement ? Appelez le médecin le jour même : cela peut être un delirium.",
                "Restez calme, parlez brièvement et doucement, ne discutez pas.",
                "Notez quand cela arrive : vous verrez apparaître des schémas.",
                "Les médicaments seulement après avoir vérifié les causes, avec une prudence particulière en cas de corps de Lewy.",
            ],
            "body": """
<h2>Pourquoi une personne atteinte de démence s'agite-t-elle ?</h2>
<p>Une personne atteinte de démence ne fait pas exprès d'être difficile. L'agitation, les cris, les allées et venues ou l'agressivité ont presque toujours une raison, même si elle ne se voit pas tout de suite. Les recommandations conseillent donc de <strong>chercher d'abord les causes</strong> avant de commencer un traitement. Causes fréquentes :</p>
<ul>
<li><strong>Le corps</strong> : douleur, infection (par exemple urinaire), constipation, faim ou soif, fatigue ou mauvais sommeil, effets secondaires de médicaments.</li>
<li><strong>Les sens</strong> : mal voir ou mal entendre, hallucinations.</li>
<li><strong>L'environnement</strong> : trop de bruit ou de monde, trop chaud ou trop froid, un lieu inconnu.</li>
<li><strong>Les émotions et le contact</strong> : peur, ennui, ne pas se sentir compris, une tâche trop difficile, se sentir bousculé.</li>
</ul>

<h2>Reconnaître un delirium</h2>
<p>Le <strong>delirium</strong> est une confusion soudaine et forte. Il est fréquent chez les personnes atteintes de démence, mais difficile à repérer car il ressemble à la démence. Soyez attentif si la personne change <strong>en quelques heures ou jours</strong> : beaucoup plus confuse, moins attentive, agitée ou au contraire très somnolente, hallucinations, sommeil ou appétit modifiés. Les causes possibles sont une infection, une déshydratation, une constipation, une douleur ou un médicament. Un delirium nécessite un médecin <strong>le jour même</strong>.</p>

<h2>Que faire sur le moment ?</h2>
<ol>
<li><strong>Restez calme</strong> : voix douce, phrases courtes, ne pas discuter ni corriger.</li>
<li><strong>Laissez de l'espace</strong> : ne vous approchez pas trop, laissez la personne marcher si c'est possible.</li>
<li><strong>Reconnaissez l'émotion</strong> : « Tu es en colère, je le vois. Je suis là. »</li>
<li><strong>Réduisez les stimulations</strong> : télé ou radio éteinte, moins de monde dans la pièce.</li>
<li><strong>Proposez quelque chose de familier</strong> : une musique de sa jeunesse, à boire, une promenade calme.</li>
<li><strong>Veillez à la sécurité</strong> : retirez les objets dangereux et éloignez-vous si vous ne vous sentez pas en sécurité.</li>
</ol>

<h2>Prévenir l'agitation</h2>
<ul>
<li><strong>Repérez les schémas</strong> : toujours à la même heure, pendant la toilette, quand il y a de la visite ?</li>
<li><strong>Une journée structurée</strong> qui alterne repos et activité.</li>
<li><strong>Lumière du jour et mouvement</strong> en journée pour un meilleur sommeil.</li>
<li><strong>Moins de café</strong> et de caféine, surtout l'après-midi.</li>
<li><strong>Des activités adaptées</strong> : ce que la personne sait encore faire et aime apporte du calme.</li>
</ul>

<h2>Et les médicaments ?</h2>
<p>Ce n'est qu'après avoir vérifié la douleur, une infection et l'environnement qu'un médecin peut envisager des calmants. Les antipsychotiques sont réservés à des situations exceptionnelles en cas de démence, et particulièrement risqués dans la démence à corps de Lewy ou parkinsonienne. Lisez <a href=\"medicaments-demence-corps-de-lewy.html\">notre article sur les médicaments et la démence à corps de Lewy</a>.</p>
<p>Et ne vous oubliez pas. L'agitation et l'agressivité sont dures à vivre. Ce n'est pas dirigé contre vous, et demander de l'aide est une force, pas une faiblesse.</p>
""",
            "doctor": "<p>Appelez le médecin <strong>le jour même</strong> en cas de changement <strong>soudain</strong> de comportement ou de confusion, surtout avec fièvre, douleur, moins de boisson, absence d'urine ou somnolence. En cas de danger pour votre proche ou pour vous : <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Dans Dear Larbi, <strong>« Que faire ? »</strong> vérifie d'abord, en cas d'agitation, la piste de la douleur, d'une infection ou des médicaments. Le <strong>journal</strong> montre les schémas au fil des jours. Et sur l'écran <strong>Aujourd'hui</strong>, votre proche peut toucher lui-même « J'ai besoin de calme » pour un écran de calme qui respire avec lui.</p>",
        },
    },
    # ------------------------------------------------------------------ 4
    {
        "id": "washing",
        "sources": ["as_wash1", "as_wash2", "asc_bath", "aa_bath"],
        "nl": {
            "slug": "dementie-weigert-wassen",
            "title": "Iemand met dementie wil zich niet wassen: wat helpt?",
            "short": "Weigert zich te wassen",
            "desc": "Je naaste met dementie weigert te douchen of zich te wassen? Waarom dat vaak gebeurt en praktische tips die echt helpen: rust, warmte, privacy en kleine stappen.",
            "lead": "Weigeren te wassen is een van de moeilijkste momenten in de zorg. Met een paar aanpassingen wordt het vaak rustiger, voor jullie allebei.",
            "quick": [
                "Zoek waarom: vergeten hoe het moet, denken dat het al gebeurd is, schaamte, angst, kou of pijn.",
                "Zorg voor een warme badkamer en zet alles vooraf klaar.",
                "Leg één stap tegelijk uit en laat zelf doen wat nog lukt.",
                "Bescherm de privacy: een handdoek om de schouders helpt.",
                "Is iemand al boos? Stel uit en probeer later. Een wasbeurt met een washandje is ook goed.",
            ],
            "body": """
<h2>Waarom weigert iemand zich te wassen?</h2>
<p>Dementie raakt het geheugen, het tijdsbesef en zelfs de reuk. Daardoor merkt iemand vaak niet meer dat het tijd is om te wassen, of denkt hij oprecht dat hij al gewassen is. Andere redenen:</p>
<ul>
<li><strong>Vergeten hoe het moet</strong>: de stappen van wassen of aankleden lukken niet meer.</li>
<li><strong>Schaamte</strong>: hulp krijgen bij zoiets intiems voelt ongemakkelijk.</li>
<li><strong>Angst</strong>: voor stromend water, voor vallen, voor een kille badkamer.</li>
<li><strong>Lichamelijke klachten</strong>: pijn, stijfheid, moeheid.</li>
<li><strong>Somberheid</strong>: \"het heeft geen zin\". Bespreek dat met de huisarts.</li>
</ul>

<h2>Tips die vaak helpen</h2>
<ol>
<li><strong>Volg vroegere gewoontes.</strong> Was iemand altijd een badmens, of douchte hij 's avonds? Een andere routine kan verwarren.</li>
<li><strong>Zet alles klaar voor je het vraagt</strong>: handdoeken, washandje, zeep, propere kleren. Zo hoeft niemand te wachten in de kou.</li>
<li><strong>Maak het warm en veilig</strong>: verwarm de badkamer, controleer de watertemperatuur, gebruik een antislipmat.</li>
<li><strong>Eén stap tegelijk</strong>: korte, rustige uitleg. \"Hier is het washandje. Nu je gezicht.\"</li>
<li><strong>Laat zelf doen wat kan.</strong> Een washandje in de hand houdt iemand betrokken en geeft waardigheid.</li>
<li><strong>Bescherm de privacy</strong>: een handdoek om de schouders of over de schoot, alleen ontbloten wat gewassen wordt.</li>
<li><strong>Water niet in het gezicht</strong>: gebruik een handdouche of een kan, en laat iemand zelf de douchekop vasthouden als dat helpt.</li>
<li><strong>Kies het juiste moment</strong>: bijvoorbeeld voor er bezoek komt of voor een uitstap. Is iemand al gespannen of boos, stel het dan uit en probeer later opnieuw.</li>
<li><strong>Het hoeft niet altijd een douche te zijn.</strong> Een wasbeurt aan de lavabo of met een warm washandje is ook goed. Belangrijk is vooral: handen wassen na het toilet en voor het eten.</li>
</ol>

<h2>Hulpmiddelen en hulp van buitenaf</h2>
<ul>
<li><strong>Handgrepen, een douchestoel en een antislipmat</strong> maken wassen veiliger.</li>
<li>Een <strong>ergotherapeut</strong> kan advies geven over de badkamer en hulpmiddelen.</li>
<li><strong>Thuisverpleging</strong> kan helpen bij het wassen. Vraag ernaar bij de huisarts of het ziekenfonds. Soms aanvaardt iemand hulp van een verpleegkundige makkelijker dan van een zoon of dochter.</li>
</ul>
""",
            "doctor": "<p>Spreek met de huisarts als het weigeren samengaat met <strong>pijn, somberheid, plotse verandering</strong> of als je je zorgen maakt over de hygiëne of de huid (rode plekken, wondjes). Plotse verwardheid of koorts: <strong>dezelfde dag</strong> bellen.</p>",
            "app": "<p>In Dear Larbi vind je onder <strong>\"Wat nu?\" → \"Weigert zich te wassen of aan te kleden\"</strong> deze stappen altijd bij de hand. In <strong>Familie</strong> verdeel je de taken, zodat niet alles op één persoon valt. En in het <strong>dagboek</strong> zie je welk moment van de dag het beste lukt.</p>",
        },
        "fr": {
            "slug": "demence-refuse-se-laver",
            "title": "Une personne atteinte de démence refuse de se laver : que faire ?",
            "short": "Refuse de se laver",
            "desc": "Votre proche atteint de démence refuse la douche ou la toilette ? Pourquoi cela arrive souvent et des conseils pratiques qui aident vraiment : calme, chaleur, intimité et petites étapes.",
            "lead": "Le refus de se laver est l'un des moments les plus difficiles des soins. Avec quelques adaptations, cela devient souvent plus calme, pour vous deux.",
            "quick": [
                "Cherchez pourquoi : oubli des gestes, impression de s'être déjà lavé, gêne, peur, froid ou douleur.",
                "Chauffez la salle de bain et préparez tout à l'avance.",
                "Expliquez une étape à la fois et laissez faire ce qui est encore possible.",
                "Préservez l'intimité : une serviette sur les épaules aide.",
                "La personne est déjà fâchée ? Reportez et réessayez plus tard. Une toilette au gant suffit aussi.",
            ],
            "body": """
<h2>Pourquoi une personne refuse-t-elle de se laver ?</h2>
<p>La démence touche la mémoire, la notion du temps et même l'odorat. La personne ne remarque souvent plus qu'il est temps de se laver, ou pense sincèrement l'avoir déjà fait. Autres raisons :</p>
<ul>
<li><strong>Oubli des gestes</strong> : les étapes de la toilette ou de l'habillage ne se font plus.</li>
<li><strong>La gêne</strong> : être aidé pour un geste si intime est inconfortable.</li>
<li><strong>La peur</strong> : de l'eau qui coule, de tomber, d'une salle de bain froide.</li>
<li><strong>Des troubles physiques</strong> : douleur, raideur, fatigue.</li>
<li><strong>Le moral</strong> : « à quoi bon ». Parlez-en au médecin traitant.</li>
</ul>

<h2>Des conseils qui aident souvent</h2>
<ol>
<li><strong>Respectez les habitudes d'avant.</strong> La personne préférait-elle le bain, ou la douche le soir ? Changer de routine peut perturber.</li>
<li><strong>Préparez tout avant de proposer</strong> : serviettes, gant, savon, vêtements propres. Ainsi personne n'attend dans le froid.</li>
<li><strong>Chaleur et sécurité</strong> : chauffez la salle de bain, vérifiez la température de l'eau, utilisez un tapis antidérapant.</li>
<li><strong>Une étape à la fois</strong> : explications courtes et calmes. « Voici le gant. Maintenant le visage. »</li>
<li><strong>Laissez faire ce qui est possible.</strong> Un gant de toilette en main garde la personne impliquée et respecte sa dignité.</li>
<li><strong>Préservez l'intimité</strong> : une serviette sur les épaules ou les genoux, ne découvrir que ce qu'on lave.</li>
<li><strong>Pas d'eau sur le visage</strong> : utilisez une douchette ou un pichet, et laissez la personne tenir le pommeau si cela aide.</li>
<li><strong>Choisissez le bon moment</strong> : par exemple avant une visite ou une sortie. Si la personne est déjà tendue ou fâchée, reportez et réessayez plus tard.</li>
<li><strong>Pas forcément une douche.</strong> Une toilette au lavabo ou avec un gant chaud suffit aussi. L'essentiel : se laver les mains après les toilettes et avant les repas.</li>
</ol>

<h2>Aides et soutien extérieur</h2>
<ul>
<li><strong>Barres d'appui, chaise de douche et tapis antidérapant</strong> rendent la toilette plus sûre.</li>
<li>Un <strong>ergothérapeute</strong> peut conseiller sur la salle de bain et le matériel.</li>
<li>Les <strong>soins infirmiers à domicile</strong> peuvent aider pour la toilette. Renseignez-vous auprès du médecin traitant ou de la mutualité. Parfois, une personne accepte plus facilement l'aide d'un infirmier que celle de son fils ou de sa fille.</li>
</ul>
""",
            "doctor": "<p>Parlez-en au médecin traitant si le refus s'accompagne de <strong>douleur, de tristesse, d'un changement soudain</strong>, ou si l'hygiène ou la peau vous inquiètent (rougeurs, petites plaies). Confusion soudaine ou fièvre : appelez <strong>le jour même</strong>.</p>",
            "app": "<p>Dans Dear Larbi, <strong>« Que faire ? » → « Refuse de se laver ou de s’habiller »</strong> garde ces étapes toujours à portée de main. Dans <strong>Famille</strong>, vous répartissez les tâches pour que tout ne repose pas sur une seule personne. Et le <strong>journal</strong> montre à quel moment de la journée cela se passe le mieux.</p>",
        },
    },
]
