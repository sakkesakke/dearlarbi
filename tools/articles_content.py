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

SRC.update({
    "nhs_dlb_main": ("NHS — Dementia with Lewy bodies", "https://www.nhs.uk/conditions/dementia-with-lewy-bodies/"),
    "nhs_dlb_sym": ("NHS — Dementia with Lewy bodies: symptoms", "https://www.nhs.uk/conditions/dementia-with-lewy-bodies/symptoms/"),
    "hse_dlb": ("HSE (Ireland) — Dementia with Lewy bodies", "https://www.hse.ie/conditions/dementia-lewy-bodies/"),
    "as_del": ("Alzheimer's Society — Delirium: symptoms, diagnosis and treatment", "https://www.alzheimers.org.uk/delirium"),
    "duk_del": ("Dementia UK — Delirium and dementia", "https://www.dementiauk.org/delirium/"),
    "glos_del": ("Gloucestershire Hospitals NHS — Delirium (patient leaflet)", "https://www.gloshospitals.nhs.uk/your-visit/patient-information-leaflets/delirium-ghpi1174/"),
    "alv_brochure": ("Alzheimer Liga Vlaanderen — Brochure familiegroepen, praatcafés en inloophuizen (provincie Antwerpen, 2025)", "https://www.laakdal.be/gemeenschappelijke-brochure-antwerpen-2025"),
    "ecd": ("Expertisecentrum Dementie Vlaanderen — dementie.be", "https://www.dementie.be"),
    "baluchon": ("RTBF — Alzheimer, aidants proches : vous n'êtes pas seuls (Baluchon Alzheimer)", "https://www.rtbf.be/article/alzheimer-aidants-proches-vous-n-etes-pas-seuls-9936943"),
    "aidants": ("La Libre — Semaine des Aidants Proches (Wallonie et Bruxelles)", "https://www.lalibre.be/dernieres-depeches/2024/09/25/plus-de-70-activites-organisees-dans-le-cadre-de-la-11e-semaine-des-aidants-proches-SEVGBVTN2ZE7HDXMECLCGDYO4Y/"),
    "duk_self": ("Dementia UK — Looking after yourself as a carer", "https://www.dementiauk.org/information-and-support/looking-after-yourself-as-a-carer/looking-after-yourself-when-youre-caring-for-someone-with-dementia/"),
    "as_carer": ("Alzheimer's Society — Carers: looking after yourself (factsheet 523)", "https://www.alzheimers.org.uk/factsheet/523"),
    "nhs_look": ("NHS — Looking after someone with dementia", "https://nhs.uk/conditions/dementia/living-with-dementia/looking-after-someone"),
    "da_self": ("Dementia Australia — Taking care of yourself (help sheet, PDF)", "https://www.dementia.org.au/sites/default/files/2025-08/Helpsheet-LookingAfterFamiliesAndCarers_02-TakingCareOfYourself_english.pdf"),
})

ARTICLES += [
    # ------------------------------------------------------------------ 5
    {
        "id": "lbd",
        "sources": ["nhs_dlb_main", "nhs_dlb_sym", "hse_dlb", "lbs_hall"],
        "nl": {
            "slug": "wat-is-lewy-body-dementie",
            "title": "Wat is Lewy body dementie? Uitleg voor families",
            "short": "Wat is Lewy body dementie?",
            "desc": "Lewy body dementie uitgelegd in gewone taal: de typische klachten (hallucinaties, schommelingen, bewegen, slaap), hoe de diagnose gesteld wordt, wat helpt en waar families op moeten letten.",
            "lead": "Je naaste kreeg de diagnose Lewy body dementie, of de arts denkt eraan. Wat betekent dat? Hier vind je de belangrijkste dingen om te weten, zonder vakjargon.",
            "quick": [
                "Lewy body dementie is een van de meest voorkomende vormen van dementie.",
                "Typisch: dingen zien die er niet zijn, sterke schommelingen van dag tot dag, trager bewegen en onrustig slapen.",
                "Het geheugen is in het begin vaak minder aangetast dan bij alzheimer.",
                "Er is geen genezing, maar behandeling en een goede aanpak helpen.",
                "Belangrijk: antipsychotica kunnen bij deze vorm gevaarlijk zijn. Zeg altijd dat het om Lewy body dementie gaat.",
            ],
            "body": """
<h2>Wat gebeurt er in de hersenen?</h2>
<p>Bij Lewy body dementie vormen zich kleine klonters eiwit (\"Lewy bodies\") in zenuwcellen van de hersenen. Ze stapelen zich op in de delen die zorgen voor denken, zien en bewegen. Hoe dat precies schade geeft, weet men nog niet goed. De ziekte begint meestal na 65, ontwikkelt zich langzaam en wordt over meerdere jaren erger. Erfelijk is ze zelden.</p>
<p>Je hoort ook de term <strong>Lewy body ziekte</strong>. Artsen gebruiken die soms liever, omdat niet iedereen met deze ziekte al dementie heeft.</p>

<h2>De typische klachten</h2>
<ul>
<li><strong>Hallucinaties</strong>: dingen zien (soms horen of ruiken) die er niet zijn. Vaak mensen of dieren, heel levendig. Lees <a href=\"hallucinaties-lewy-body-dementie.html\">wat je kunt doen bij hallucinaties</a>.</li>
<li><strong>Schommelingen</strong>: de ene dag of het ene uur helder, het volgende verward of heel slaperig. Dat kan onverwacht wisselen, binnen minuten of uren.</li>
<li><strong>Bewegen</strong>: trager bewegen, stijve spieren, beven, onzeker stappen en vallen, zoals bij parkinson.</li>
<li><strong>Slaap</strong>: praten in de slaap, dromen \"naspelen\" (slaan, roepen), en overdag veel slapen.</li>
<li><strong>Denken</strong>: trager denken, moeite met begrijpen, oordelen en inschatten van afstanden. Het geheugen is vaak pas later sterk aangetast.</li>
<li><strong>Andere</strong>: flauwvallen of duizeligheid bij het rechtstaan, slikproblemen, somberheid en angst.</li>
</ul>

<h2>Hoe wordt de diagnose gesteld?</h2>
<p>Er is geen enkele test die het meteen bewijst. De arts kijkt naar het geheel: de klachten (vooral de typische combinatie hierboven), tests van het denkvermogen, bloedonderzoek om andere oorzaken uit te sluiten, en soms hersenscans. Vaak gebeurt dat in een geheugenkliniek of bij een neuroloog of geriater.</p>

<h2>Wat helpt?</h2>
<ul>
<li><strong>Medicijnen tegen dementie</strong> (cholinesteraseremmers) kunnen helpen bij het denken en soms bij hallucinaties.</li>
<li><strong>Andere medicijnen</strong> kunnen gericht helpen, bijvoorbeeld bij bewegingsklachten of bij de typische droomslaapstoornis. De arts weegt telkens voor- en nadelen af, want sommige middelen kunnen andere klachten erger maken.</li>
<li><strong>Therapie</strong>: kinesitherapie voor bewegen en vallen, ergotherapie voor het dagelijks leven, logopedie bij slik- en spraakproblemen.</li>
<li><strong>Het huis aanpassen</strong>: goed licht, geen struikelgevaar, handgrepen en leuningen.</li>
<li><strong>Rust en structuur</strong>, en begrip voor de goede en slechte dagen.</li>
</ul>

<h2>Waar moet je als familie extra op letten?</h2>
<ul>
<li><strong>Antipsychotica</strong> kunnen bij Lewy body dementie zware reacties geven. Lees <a href=\"medicijnen-lewy-body-dementie.html\">ons artikel over medicijnen</a> en draag een kaart met de diagnose bij je.</li>
<li><strong>Vallen</strong>: let op bij het rechtstaan (bloeddruk) en zorg voor een veilige weg naar het toilet, ook 's nachts.</li>
<li><strong>Slikken</strong>: verslikken kan tot een longontsteking leiden. Vraag advies aan een logopedist als je naaste vaak hoest bij het eten.</li>
<li><strong>Plotse verslechtering</strong> is niet altijd \"de ziekte\": het kan ook een <a href=\"delier-herkennen.html\">delier</a> zijn.</li>
</ul>
""",
            "doctor": "<p>Bel de huisarts als de klachten <strong>plots</strong> veel erger worden, bij een val met hoofdletsel, bij hoge koorts, of als je naaste veel minder drinkt of eet. Bij bewusteloosheid, ernstige ademnood of een zware val: <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Kies in Dear Larbi \"Lewy body dementie\" en alles past zich aan: de tips, de waarschuwingen, het dagboek (met schommelingen en hallucinaties) en de <strong>alarmkaart</strong> met een waarschuwing voor antipsychotica. Zo heeft de hele familie dezelfde informatie.</p>",
        },
        "fr": {
            "slug": "demence-a-corps-de-lewy",
            "title": "Qu'est-ce que la démence à corps de Lewy ? Explications pour les familles",
            "short": "La démence à corps de Lewy",
            "desc": "La démence à corps de Lewy expliquée simplement : les symptômes typiques (hallucinations, fluctuations, mouvements, sommeil), le diagnostic, ce qui aide et les points d'attention pour les familles.",
            "lead": "Votre proche a reçu un diagnostic de démence à corps de Lewy, ou le médecin l'envisage. Qu'est-ce que cela signifie ? Voici l'essentiel, sans jargon.",
            "quick": [
                "La démence à corps de Lewy est l'une des formes de démence les plus fréquentes.",
                "Typique : voir des choses qui ne sont pas là, de fortes variations d'un jour à l'autre, des mouvements ralentis et un sommeil agité.",
                "La mémoire est souvent moins touchée au début que dans la maladie d'Alzheimer.",
                "Il n'existe pas de guérison, mais un traitement et un bon accompagnement aident.",
                "Important : les antipsychotiques peuvent être dangereux dans cette forme. Précisez toujours qu'il s'agit d'une démence à corps de Lewy.",
            ],
            "body": """
<h2>Que se passe-t-il dans le cerveau ?</h2>
<p>Dans la démence à corps de Lewy, de petits amas de protéines (les « corps de Lewy ») se forment dans les cellules nerveuses du cerveau. Ils s'accumulent dans les zones qui gèrent la pensée, la vision et le mouvement. On ne sait pas encore exactement comment ils causent des dégâts. La maladie débute généralement après 65 ans, évolue lentement et s'aggrave sur plusieurs années. Elle est rarement héréditaire.</p>

<h2>Les symptômes typiques</h2>
<ul>
<li><strong>Hallucinations</strong> : voir (parfois entendre ou sentir) des choses qui ne sont pas là. Souvent des personnes ou des animaux, très vivants. Lisez <a href=\"hallucinations-demence-corps-de-lewy.html\">que faire face aux hallucinations</a>.</li>
<li><strong>Fluctuations</strong> : un jour ou une heure lucide, le moment suivant confus ou très somnolent. Cela peut changer de façon inattendue, en quelques minutes ou heures.</li>
<li><strong>Mouvements</strong> : lenteur, raideur, tremblements, marche instable et chutes, comme dans la maladie de Parkinson.</li>
<li><strong>Sommeil</strong> : parler en dormant, « vivre » ses rêves (frapper, crier), et beaucoup dormir la journée.</li>
<li><strong>Pensée</strong> : pensée ralentie, difficultés à comprendre, à juger et à évaluer les distances. La mémoire n'est souvent fortement touchée que plus tard.</li>
<li><strong>Autres</strong> : malaises ou vertiges en se levant, troubles de la déglutition, tristesse et anxiété.</li>
</ul>

<h2>Comment pose-t-on le diagnostic ?</h2>
<p>Aucun test unique ne le prouve directement. Le médecin regarde l'ensemble : les symptômes (surtout la combinaison typique ci-dessus), des tests des capacités mentales, des prises de sang pour exclure d'autres causes et parfois des examens d'imagerie du cerveau. Cela se fait souvent dans une clinique de la mémoire, chez un neurologue ou un gériatre.</p>

<h2>Qu'est-ce qui aide ?</h2>
<ul>
<li><strong>Les médicaments contre la démence</strong> (inhibiteurs de la cholinestérase) peuvent aider la pensée et parfois les hallucinations.</li>
<li><strong>D'autres médicaments</strong> peuvent cibler par exemple les troubles moteurs ou le trouble du sommeil paradoxal typique. Le médecin pèse chaque fois le pour et le contre, car certains peuvent aggraver d'autres symptômes.</li>
<li><strong>Les thérapies</strong> : kinésithérapie pour la marche et les chutes, ergothérapie pour la vie quotidienne, logopédie pour la déglutition et la parole.</li>
<li><strong>Adapter le logement</strong> : bon éclairage, pas d'obstacles, barres d'appui et rampes.</li>
<li><strong>Calme et routine</strong>, et de la compréhension pour les bons et les mauvais jours.</li>
</ul>

<h2>Les points d'attention pour la famille</h2>
<ul>
<li><strong>Les antipsychotiques</strong> peuvent provoquer des réactions graves. Lisez <a href=\"medicaments-demence-corps-de-lewy.html\">notre article sur les médicaments</a> et gardez une carte avec le diagnostic.</li>
<li><strong>Les chutes</strong> : attention en se levant (tension) et prévoyez un chemin sûr vers les toilettes, aussi la nuit.</li>
<li><strong>La déglutition</strong> : les fausses routes peuvent mener à une pneumonie. Demandez l'avis d'un logopède si votre proche tousse souvent en mangeant.</li>
<li><strong>Une aggravation soudaine</strong> n'est pas toujours « la maladie » : cela peut être un <a href=\"delirium-reconnaitre.html\">delirium</a>.</li>
</ul>
""",
            "doctor": "<p>Appelez le médecin traitant si les symptômes s'aggravent <strong>soudainement</strong>, après une chute avec choc à la tête, en cas de forte fièvre, ou si votre proche boit ou mange beaucoup moins. En cas de perte de conscience, de grande difficulté à respirer ou de chute grave : <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Choisissez « démence à corps de Lewy » dans Dear Larbi et tout s'adapte : les conseils, les avertissements, le journal (avec fluctuations et hallucinations) et la <strong>carte d'alerte</strong> avec un avertissement sur les antipsychotiques. Toute la famille a ainsi les mêmes informations.</p>",
        },
    },
    # ------------------------------------------------------------------ 6
    {
        "id": "delirium",
        "sources": ["as_del", "duk_del", "da_del", "glos_del"],
        "nl": {
            "slug": "delier-herkennen",
            "title": "Delier bij dementie: plotse verwardheid herkennen",
            "short": "Delier herkennen",
            "desc": "Je naaste met dementie is plots veel verwarder, suffer of onrustiger? Dat kan een delier zijn: ernstig maar vaak behandelbaar. Zo herken je het, dit zijn de oorzaken en zo handel je snel.",
            "lead": "Een delier lijkt op \"de dementie die erger wordt\", maar is iets anders: een plotse verwardheid met een lichamelijke oorzaak. Snel handelen maakt het verschil.",
            "quick": [
                "Een delier is een plotse, sterke verwardheid: het ontstaat in uren of dagen.",
                "Het komt veel voor bij mensen met dementie en is makkelijk te missen.",
                "Vaak zit er een oorzaak achter: infectie, uitdroging, verstopping, pijn, een medicijn.",
                "Bel dezelfde dag de huisarts. Wacht niet tot het vanzelf overgaat.",
                "Bij ernstige ziekte of gevaar: 112.",
            ],
            "body": """
<h2>Wat is een delier?</h2>
<p>Een delier is een <strong>plotse verandering</strong> in het denken: iemand wordt veel verwarder, gedesoriënteerd of kan zich niet meer concentreren. Bij dementie zijn die dingen er soms ook, maar bij een delier gebeurt het <strong>snel</strong>, in uren of dagen. Ouderen en mensen met dementie krijgen het veel vaker, zeker in het ziekenhuis.</p>
<p>Een delier is ernstig en kan zelden levensbedreigend zijn, maar het is vaak goed te behandelen. Als de oorzaken gevonden en aangepakt worden, knappen de meeste mensen binnen enkele dagen op. Soms duurt het langer.</p>

<h2>Hoe herken je het?</h2>
<ul>
<li>Veel verwarder dan gewoonlijk, of verward op een andere manier.</li>
<li>Moeite om de aandacht ergens bij te houden.</li>
<li><strong>Onrustig, prikkelbaar of agressief</strong> (het \"drukke\" delier), <strong>of juist heel stil, suf en teruggetrokken</strong> (het \"stille\" delier, dat vaak gemist wordt).</li>
<li>Nieuwe hallucinaties of achterdocht.</li>
<li>Anders slapen of eten, minder drinken.</li>
<li>Schommelingen in de loop van de dag.</li>
</ul>
<p><strong>Let op bij Lewy body dementie:</strong> schommelingen en hallucinaties horen daar al bij, waardoor een delier nog makkelijker gemist wordt. Neem elke plotse of onverwachte verandering ernstig.</p>

<h2>Wat zijn de oorzaken?</h2>
<p>Bijna alles kan een delier uitlokken, en vaak zijn er meerdere oorzaken tegelijk. De meest voorkomende:</p>
<ul>
<li><strong>Infectie</strong>, bijvoorbeeld van de blaas of de longen.</li>
<li><strong>Uitdroging</strong> en te weinig eten.</li>
<li><strong>Verstopping</strong> of niet kunnen plassen.</li>
<li><strong>Pijn</strong>.</li>
<li><strong>Medicijnen</strong>: een nieuw middel, een andere dosis of plots stoppen.</li>
<li>Een operatie, een val, slecht slapen, een nieuwe omgeving.</li>
</ul>

<h2>Wat doe je?</h2>
<ol>
<li><strong>Bel dezelfde dag de huisarts</strong> en zeg: \"Ik denk aan een delier, hij of zij is sinds gisteren veel verwarder.\" Wacht niet af.</li>
<li><strong>Noteer wat je ziet</strong>: sinds wanneer, wat er veranderd is, koorts, plassen, drinken, nieuwe medicijnen.</li>
<li><strong>Breng de medicijnlijst</strong> mee naar de arts of het ziekenhuis.</li>
<li><strong>Blijf geruststellen</strong>: rustige stem, vertrouwde gezichten, goed licht overdag en rust 's nachts, bril en hoortoestel op.</li>
<li><strong>Laat drinken</strong>, als dat veilig kan.</li>
</ol>

<h2>Een delier voorkomen</h2>
<ul>
<li>Genoeg drinken en eten, en letten op de stoelgang.</li>
<li>Infecties en pijn snel laten behandelen.</li>
<li>Bril en hoortoestel dragen, een klok en kalender in zicht.</li>
<li>Bewegen overdag, een goede nachtrust.</li>
<li>Bij een ziekenhuisopname: vertrouwde spullen meenemen, zoveel mogelijk aanwezig zijn, en het personeel vertellen hoe je naaste \"normaal\" is.</li>
</ul>
""",
            "doctor": "<p>Een vermoeden van delier betekent: <strong>dezelfde dag</strong> een arts. Lijkt je naaste <strong>ernstig of plots heel ziek</strong> (hoge koorts, ademnood, niet meer wakker te krijgen)? Bel <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Het <strong>dagboek</strong> in Dear Larbi laat zien hoe je naaste \"normaal\" is, zodat je een plotse verandering sneller opmerkt en de arts duidelijke informatie kunt geven. Onder <strong>\"Wat nu?\"</strong> vind je de stappen bij \"plots veel suffer of verwarder dan gisteren\".</p>",
        },
        "fr": {
            "slug": "delirium-reconnaitre",
            "title": "Delirium et démence : reconnaître une confusion soudaine",
            "short": "Reconnaître un delirium",
            "desc": "Votre proche atteint de démence est soudain beaucoup plus confus, somnolent ou agité ? Cela peut être un delirium : grave mais souvent traitable. Comment le reconnaître, ses causes et comment agir vite.",
            "lead": "Un delirium ressemble à « la démence qui s'aggrave », mais c'est autre chose : une confusion soudaine avec une cause physique. Agir vite fait toute la différence.",
            "quick": [
                "Le delirium est une confusion soudaine et forte : il apparaît en quelques heures ou jours.",
                "Il est fréquent chez les personnes atteintes de démence et facile à manquer.",
                "Il a souvent une cause : infection, déshydratation, constipation, douleur, médicament.",
                "Appelez le médecin le jour même. N'attendez pas que cela passe tout seul.",
                "En cas de maladie grave ou de danger : 112.",
            ],
            "body": """
<h2>Qu'est-ce qu'un delirium ?</h2>
<p>Le delirium est un <strong>changement soudain</strong> de la pensée : la personne devient beaucoup plus confuse, désorientée ou n'arrive plus à se concentrer. Dans la démence, ces signes peuvent exister, mais dans un delirium cela arrive <strong>vite</strong>, en quelques heures ou jours. Les personnes âgées et atteintes de démence en souffrent beaucoup plus souvent, surtout à l'hôpital.</p>
<p>Le delirium est grave et peut, rarement, mettre la vie en danger, mais il se traite souvent bien. Quand les causes sont trouvées et traitées, la plupart des personnes vont mieux en quelques jours. Parfois, cela prend plus de temps.</p>

<h2>Comment le reconnaître ?</h2>
<ul>
<li>Beaucoup plus confus que d'habitude, ou confus d'une autre manière.</li>
<li>Difficulté à rester attentif.</li>
<li><strong>Agité, irritable ou agressif</strong> (delirium « hyperactif »), <strong>ou au contraire très calme, somnolent et replié</strong> (delirium « hypoactif », souvent manqué).</li>
<li>Nouvelles hallucinations ou méfiance.</li>
<li>Sommeil ou appétit modifiés, boit moins.</li>
<li>Variations au cours de la journée.</li>
</ul>
<p><strong>Attention dans la démence à corps de Lewy :</strong> fluctuations et hallucinations en font déjà partie, ce qui rend le delirium encore plus facile à manquer. Prenez au sérieux tout changement soudain ou inattendu.</p>

<h2>Quelles sont les causes ?</h2>
<p>Presque tout peut déclencher un delirium, et souvent plusieurs causes s'additionnent. Les plus fréquentes :</p>
<ul>
<li><strong>Une infection</strong>, par exemple urinaire ou pulmonaire.</li>
<li><strong>La déshydratation</strong> et le manque de nourriture.</li>
<li><strong>La constipation</strong> ou une rétention d'urine.</li>
<li><strong>La douleur</strong>.</li>
<li><strong>Les médicaments</strong> : un nouveau traitement, une autre dose ou un arrêt brutal.</li>
<li>Une opération, une chute, un mauvais sommeil, un nouvel environnement.</li>
</ul>

<h2>Que faire ?</h2>
<ol>
<li><strong>Appelez le médecin traitant le jour même</strong> et dites : « Je pense à un delirium, il ou elle est beaucoup plus confus depuis hier. » N'attendez pas.</li>
<li><strong>Notez ce que vous observez</strong> : depuis quand, ce qui a changé, fièvre, urine, boisson, nouveaux médicaments.</li>
<li><strong>Prenez la liste des médicaments</strong> chez le médecin ou à l'hôpital.</li>
<li><strong>Continuez à rassurer</strong> : voix calme, visages familiers, bonne lumière le jour et calme la nuit, lunettes et appareil auditif.</li>
<li><strong>Faites boire</strong>, si c'est sans danger.</li>
</ol>

<h2>Prévenir le delirium</h2>
<ul>
<li>Boire et manger suffisamment, surveiller le transit.</li>
<li>Faire traiter rapidement les infections et la douleur.</li>
<li>Porter lunettes et appareil auditif, garder une horloge et un calendrier en vue.</li>
<li>Bouger en journée, bien dormir la nuit.</li>
<li>En cas d'hospitalisation : emporter des objets familiers, être présent autant que possible et expliquer au personnel comment est votre proche « d'habitude ».</li>
</ul>
""",
            "doctor": "<p>Un soupçon de delirium signifie : un médecin <strong>le jour même</strong>. Votre proche semble <strong>gravement ou soudainement très malade</strong> (forte fièvre, difficulté à respirer, impossible à réveiller) ? Appelez le <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Le <strong>journal</strong> de Dear Larbi montre comment est votre proche « d'habitude », pour repérer plus vite un changement soudain et donner au médecin des informations claires. Dans <strong>« Que faire ? »</strong>, vous trouvez les étapes pour « soudain beaucoup plus somnolent ou confus qu'hier ».</p>",
        },
    },
    # ------------------------------------------------------------------ 7
    {
        "id": "belgium",
        "sources": ["alv_brochure", "ecd", "baluchon", "aidants"],
        "nl": {
            "slug": "hulp-bij-dementie-belgie",
            "title": "Hulp bij dementie in België: waar kun je terecht?",
            "short": "Hulp bij dementie in België",
            "desc": "Overzicht voor families in Vlaanderen en Brussel: de gratis Dementielijn, familiegroepen, praatcafés, expertisecentra dementie, thuisverpleging, dagopvang en kortverblijf. Waar begin je?",
            "lead": "Na de diagnose voelen veel families zich alleen. Toch bestaat er in België veel hulp. Dit is waar je kunt beginnen.",
            "quick": [
                "Gratis luisterlijn: Dementielijn van Alzheimer Liga Vlaanderen, 0800 88 100.",
                "Lotgenoten: familiegroepen, praatcafés en inloophuizen dementie in heel Vlaanderen.",
                "Advies en doorverwijzing: de regionale expertisecentra dementie (dementie.be).",
                "Praktische hulp: huisarts, dienst maatschappelijk werk van je ziekenfonds, thuisverpleging.",
                "Even op adem komen: dagopvang en kortverblijf voor je naaste.",
            ],
            "body": """
<h2>1. Een luisterend oor en informatie</h2>
<ul>
<li><strong>Dementielijn van Alzheimer Liga Vlaanderen</strong>: <a href=\"tel:080088100\">0800&nbsp;88&nbsp;100</a> (gratis). Een team van deskundigen en ervaringsdeskundigen luistert naar je vragen en je verhaal.</li>
<li><strong>Tele-Onthaal</strong>: <a href=\"tel:106\">106</a>, dag en nacht, als je gewoon iemand nodig hebt om mee te praten.</li>
<li>Franstalig, ook in Brussel: <strong>Ligue Alzheimer</strong>, <a href=\"tel:080015225\">0800&nbsp;15&nbsp;225</a>.</li>
</ul>

<h2>2. Lotgenoten ontmoeten</h2>
<p>Praten met mensen die hetzelfde meemaken, helpt vaak meer dan je verwacht. Alzheimer Liga Vlaanderen organiseert meer dan 100 regionale <strong>familiegroepen dementie</strong> (ook voor jongdementie). Daarnaast zijn er <strong>praatcafés dementie</strong> met een thema en <strong>inloophuizen</strong> waar je zonder afspraak binnen kunt. Deelnemen is meestal gratis en zonder inschrijving.</p>

<h2>3. Advies op maat: de expertisecentra dementie</h2>
<p>Vlaanderen heeft een Expertisecentrum Dementie Vlaanderen en regionale <strong>expertisecentra dementie</strong>. Je kunt er terecht met vragen over informatie en advies, en zij verwijzen je gericht door naar hulp in je buurt. Je vindt ze via <a href=\"https://www.dementie.be\" rel=\"noopener\">dementie.be</a>.</p>

<h2>4. Praktische hulp thuis</h2>
<ul>
<li><strong>De huisarts</strong> is je eerste aanspreekpunt, ook voor doorverwijzing naar een geheugenkliniek, geriater of neuroloog.</li>
<li><strong>De dienst maatschappelijk werk van je ziekenfonds</strong> helpt met vragen over premies, tegemoetkomingen, hulpmiddelen en het regelen van zorg.</li>
<li><strong>Thuisverpleging</strong> helpt bijvoorbeeld bij wassen en medicatie, en <strong>gezinszorg</strong> bij het huishouden en de dagelijkse zorg.</li>
<li>Vraag bij je <strong>gemeente</strong> of er een mantelzorgpremie of andere steun voor mantelzorgers is.</li>
</ul>

<h2>5. Even op adem komen</h2>
<ul>
<li><strong>Dagopvang</strong> (een dagverzorgingscentrum): je naaste gaat één of meer dagen per week naar een plek met activiteiten en zorg.</li>
<li><strong>Kortverblijf</strong> in een woonzorgcentrum: enkele dagen of weken, bijvoorbeeld als jij op vakantie gaat of zelf ziek bent.</li>
<li>Ook vrijwilligers en oppasdiensten kunnen je een paar uur vrij maken.</li>
</ul>
<p>Hulp aanvaarden is geen falen. Het zorgt ervoor dat je het langer volhoudt. Lees ook <a href=\"zorgen-voor-jezelf-mantelzorger.html\">zorgen voor jezelf als mantelzorger</a>.</p>
""",
            "doctor": "<p>Bij medische vragen is de <strong>huisarts</strong> je eerste stap. Buiten de uren: de <strong>huisartsenwachtpost</strong> via <a href=\"tel:1733\">1733</a>. Bij levensgevaar: <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>In Dear Larbi staan de belangrijke hulplijnen voor jouw land altijd onder <strong>Hulp</strong>. In <strong>Familie</strong> zet je de nummers van huisarts, thuisverpleging en dagopvang samen, zodat iedereen ze heeft. En met \"hulp vragen\" stuur je de familie een concreet verzoek.</p>",
        },
        "fr": {
            "slug": "aide-demence-belgique",
            "title": "Aide et soutien pour la démence en Belgique : à qui s'adresser ?",
            "short": "Aide en Belgique",
            "desc": "Aperçu pour les familles en Wallonie et à Bruxelles : la ligne gratuite de la Ligue Alzheimer, les Alzheimer Cafés, le répit avec Baluchon Alzheimer, les associations d'aidants proches, les centres de jour et le court séjour.",
            "lead": "Après le diagnostic, beaucoup de familles se sentent seules. Pourtant, il existe beaucoup d'aide en Belgique. Voici par où commencer.",
            "quick": [
                "Ligne d'écoute gratuite : Ligue Alzheimer, 0800 15 225.",
                "Rencontres : Alzheimer Cafés et groupes de parole dans toutes les provinces et à Bruxelles.",
                "Répit à domicile : Baluchon Alzheimer Belgique.",
                "Aidants proches : associations en Wallonie et à Bruxelles.",
                "Pour souffler : centre d'accueil de jour et court séjour pour votre proche.",
            ],
            "body": """
<h2>1. Écoute et information</h2>
<ul>
<li><strong>Ligue Alzheimer</strong> : <a href=\"tel:080015225\">0800&nbsp;15&nbsp;225</a> (gratuit). Informations, écoute et orientation vers les activités près de chez vous.</li>
<li><strong>Télé-Accueil</strong> : <a href=\"tel:107\">107</a>, jour et nuit, quand vous avez simplement besoin de parler à quelqu'un.</li>
<li>En néerlandais : la <strong>Dementielijn</strong> d'Alzheimer Liga Vlaanderen, <a href=\"tel:080088100\">0800&nbsp;88&nbsp;100</a>.</li>
</ul>

<h2>2. Rencontrer d'autres familles</h2>
<p>Parler avec des personnes qui vivent la même chose aide souvent plus qu'on ne le pense. La Ligue Alzheimer organise dans toutes les provinces et à Bruxelles des <strong>Alzheimer Cafés</strong>, des groupes de parole et des conférences pour les malades et leurs proches.</p>

<h2>3. Le répit, sans culpabilité</h2>
<ul>
<li><strong>Baluchon Alzheimer Belgique</strong> offre du répit et du soutien aux aidants proches : une personne prend le relais à domicile, en respectant les habitudes de votre proche, par exemple si vous partez quelques jours ou devez être hospitalisé.</li>
<li><strong>Centre d'accueil de jour</strong> : votre proche passe une ou plusieurs journées par semaine dans un lieu avec activités et soins.</li>
<li><strong>Court séjour</strong> en maison de repos : quelques jours ou semaines, par exemple pendant vos vacances ou si vous êtes malade.</li>
</ul>

<h2>4. Le soutien aux aidants proches</h2>
<p>En Wallonie et à Bruxelles, les associations <strong>Aidants Proches</strong> défendent et soutiennent les personnes qui accompagnent un proche dépendant. Chaque année, la Semaine des Aidants Proches propose des activités de détente, de répit et d'information. Renseignez-vous aussi sur le statut d'aidant proche et sur les aides de votre commune.</p>

<h2>5. L'aide pratique à domicile</h2>
<ul>
<li><strong>Le médecin traitant</strong> est votre premier contact, aussi pour être orienté vers une clinique de la mémoire, un gériatre ou un neurologue.</li>
<li><strong>Le service social de votre mutualité</strong> aide pour les primes, les interventions, le matériel et l'organisation des soins.</li>
<li><strong>Les soins infirmiers à domicile</strong> aident par exemple pour la toilette et les médicaments, et les <strong>aides familiales</strong> pour le ménage et les soins quotidiens.</li>
</ul>
<p>Accepter de l'aide n'est pas un échec. C'est ce qui vous permet de tenir plus longtemps. Lisez aussi <a href=\"prendre-soin-de-soi-aidant.html\">prendre soin de soi quand on est aidant</a>.</p>
""",
            "doctor": "<p>Pour une question médicale, le <strong>médecin traitant</strong> est la première étape. En dehors des heures : le <strong>poste de garde</strong> via le <a href=\"tel:1733\">1733</a>. En cas de danger de mort : <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Dans Dear Larbi, les lignes d'aide importantes de votre pays sont toujours sous <strong>Aide</strong>. Dans <strong>Famille</strong>, vous rassemblez les numéros du médecin, des soins à domicile et du centre de jour pour que chacun les ait. Et vous pouvez envoyer à la famille une demande d'aide concrète.</p>",
        },
    },
    # ------------------------------------------------------------------ 8
    {
        "id": "carer",
        "sources": ["duk_self", "as_carer", "nhs_look", "da_self"],
        "nl": {
            "slug": "zorgen-voor-jezelf-mantelzorger",
            "title": "Zorgen voor jezelf als mantelzorger bij dementie",
            "short": "Zorgen voor jezelf",
            "desc": "Zorgen voor iemand met dementie is zwaar. Waarom zorgen voor jezelf geen luxe is, signalen van overbelasting, en kleine en grote manieren om op adem te komen.",
            "lead": "Het is zoals in het vliegtuig: eerst je eigen zuurstofmasker, dan dat van de ander. Wie zichzelf vergeet, houdt het niet vol.",
            "quick": [
                "Zorgen voor jezelf is geen egoïsme: je kunt pas goed zorgen als je zelf overeind blijft.",
                "Alle gevoelens mogen: verdriet, boosheid, schuld, rouw terwijl de ander er nog is.",
                "Verdeel de zorg: maak een rooster met familie en vrienden, ook voor het huishouden.",
                "Neem pauzes, ook kleine: een wandeling, een telefoontje, een uur voor jezelf.",
                "Ga naar je eigen huisarts bij slapeloosheid, somberheid of lichamelijke klachten.",
            ],
            "body": """
<h2>Waarom dit zo belangrijk is</h2>
<p>Zorgen voor iemand met dementie kan een taak van 24 uur per dag worden, lichamelijk en emotioneel. Veel mantelzorgers combineren het met werk, kinderen of hun eigen gezondheid. Als je zelf lichamelijk en emotioneel gezond blijft, kun je ook beter voor je naaste zorgen, en blijft jullie band beter.</p>

<h2>Signalen dat het te veel wordt</h2>
<ul>
<li>Je slaapt slecht of bent voortdurend moe.</li>
<li>Je bent sneller geïrriteerd, of je huilt vaker.</li>
<li>Je ziet vrienden niet meer en hebt nergens zin in.</li>
<li>Je negeert je eigen klachten: hoofdpijn, rugpijn, somberheid.</li>
<li>Je denkt: \"Als ik ermee stop, valt alles in elkaar.\"</li>
</ul>
<p>Herken je dit? Dan is het tijd om hulp te vragen. Niet later, nu.</p>

<h2>Wat helpt</h2>
<ol>
<li><strong>Praat erover</strong> met familie, vrienden of lotgenoten. Een familiegroep of praatcafé dementie kan heel veel steun geven.</li>
<li><strong>Verdeel de zorg.</strong> Maak een rooster met de familie, ook voor koken, boodschappen en poetsen. Vraag concreet: \"Kun jij dinsdag van 14 tot 17 uur?\"</li>
<li><strong>Neem regelmatig pauze</strong>: dagopvang of kortverblijf voor je naaste, of iemand die een paar uur overneemt.</li>
<li><strong>Kleine momenten tellen</strong>: een wandeling, muziek, een telefoon- of videogesprek met een vriend op een vast moment, ontspanningsoefeningen.</li>
<li><strong>Zorg voor je lichaam</strong>: regelmatig eten, bewegen, een vast slaapritme waar het kan.</li>
<li><strong>Ga naar je eigen huisarts</strong> als je klachten hebt. Zeg dat je mantelzorger bent: dat helpt om de juiste steun te krijgen.</li>
<li><strong>Geniet samen</strong> van wat nog kan: oude foto's, muziek, een hand vasthouden.</li>
</ol>

<h2>Rouw terwijl de ander er nog is</h2>
<p>Dementie verandert iemand stap voor stap. Veel mantelzorgers rouwen al lang voor het afscheid: om gesprekken die niet meer lukken, om de vader of moeder die je kende. Dat gevoel is normaal en mag er zijn. Ook na het overlijden blijft steun belangrijk, en ook dan kun je bij de Dementielijn terecht.</p>
""",
            "doctor": "<p>Ga naar je <strong>eigen huisarts</strong> als je slecht slaapt, somber bent, of lichamelijke klachten blijft negeren. Heb je gedachten om jezelf iets aan te doen? Bel de <strong>Zelfmoordlijn</strong> op <a href=\"tel:1813\">1813</a> (Vlaanderen) of, bij direct gevaar, <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Dear Larbi heeft een deel <strong>voor jou</strong> als mantelzorger: hulp vragen aan de familie met een kant-en-klaar bericht, een noodplan voor als jij uitvalt, en steun ook na het verlies. In <strong>Familie</strong> zie je wie wat doet, zodat niet alles op jou valt.</p>",
        },
        "fr": {
            "slug": "prendre-soin-de-soi-aidant",
            "title": "Prendre soin de soi quand on est aidant d'une personne atteinte de démence",
            "short": "Prendre soin de soi",
            "desc": "Accompagner une personne atteinte de démence est épuisant. Pourquoi prendre soin de soi n'est pas un luxe, les signes d'épuisement, et des petites et grandes façons de souffler.",
            "lead": "C'est comme dans l'avion : d'abord votre propre masque à oxygène, ensuite celui de l'autre. Qui s'oublie ne tient pas la distance.",
            "quick": [
                "Prendre soin de soi n'est pas de l'égoïsme : on ne peut bien aider que si l'on tient debout.",
                "Toutes les émotions sont permises : tristesse, colère, culpabilité, deuil alors que l'autre est encore là.",
                "Partagez la charge : un planning avec la famille et les amis, aussi pour les tâches ménagères.",
                "Faites des pauses, même petites : une promenade, un appel, une heure pour vous.",
                "Consultez votre propre médecin en cas d'insomnie, de tristesse ou de plaintes physiques.",
            ],
            "body": """
<h2>Pourquoi c'est si important</h2>
<p>Accompagner une personne atteinte de démence peut devenir un rôle de 24 heures sur 24, physiquement et émotionnellement. Beaucoup d'aidants le combinent avec un travail, des enfants ou leur propre santé. Si vous restez en bonne santé physique et émotionnelle, vous pourrez mieux aider votre proche, et votre relation s'en portera mieux.</p>

<h2>Les signes que c'est trop</h2>
<ul>
<li>Vous dormez mal ou êtes tout le temps fatigué.</li>
<li>Vous êtes plus vite irritable, ou vous pleurez plus souvent.</li>
<li>Vous ne voyez plus vos amis et n'avez plus envie de rien.</li>
<li>Vous ignorez vos propres symptômes : maux de tête, mal de dos, tristesse.</li>
<li>Vous pensez : « Si j'arrête, tout s'écroule. »</li>
</ul>
<p>Vous vous reconnaissez ? Il est temps de demander de l'aide. Pas plus tard : maintenant.</p>

<h2>Ce qui aide</h2>
<ol>
<li><strong>Parlez-en</strong> avec la famille, des amis ou d'autres aidants. Un Alzheimer Café ou un groupe de parole peut apporter beaucoup de soutien.</li>
<li><strong>Partagez la charge.</strong> Faites un planning avec la famille, aussi pour cuisiner, faire les courses et le ménage. Demandez concrètement : « Peux-tu venir mardi de 14 à 17 heures ? »</li>
<li><strong>Faites régulièrement une pause</strong> : centre de jour ou court séjour pour votre proche, ou quelqu'un qui prend le relais quelques heures.</li>
<li><strong>Les petits moments comptent</strong> : une promenade, de la musique, un appel ou un appel vidéo avec un ami à heure fixe, des exercices de relaxation.</li>
<li><strong>Prenez soin de votre corps</strong> : repas réguliers, mouvement, un rythme de sommeil régulier quand c'est possible.</li>
<li><strong>Consultez votre propre médecin</strong> si vous avez des symptômes. Dites que vous êtes aidant : cela aide à obtenir le bon soutien.</li>
<li><strong>Profitez ensemble</strong> de ce qui est encore possible : vieilles photos, musique, tenir une main.</li>
</ol>

<h2>Le deuil alors que l'autre est encore là</h2>
<p>La démence change une personne pas à pas. Beaucoup d'aidants vivent un deuil bien avant l'adieu : pour les conversations qui ne sont plus possibles, pour le père ou la mère qu'on a connu. C'est normal et cela a sa place. Après le décès aussi, le soutien reste important, et la Ligue Alzheimer reste à votre écoute.</p>
""",
            "doctor": "<p>Consultez votre <strong>propre médecin</strong> si vous dormez mal, êtes triste ou continuez à ignorer des plaintes physiques. Vous avez des idées de vous faire du mal ? Appelez le <strong>Centre de Prévention du Suicide</strong> au <a href=\"tel:080032123\">0800&nbsp;32&nbsp;123</a> ou, en cas de danger immédiat, le <a href=\"tel:112\">112</a>.</p>",
            "app": "<p>Dear Larbi a une partie <strong>pour vous</strong>, l'aidant : demander de l'aide à la famille avec un message tout prêt, un plan de secours si vous ne pouvez plus, et du soutien aussi après la perte. Dans <strong>Famille</strong>, vous voyez qui fait quoi, pour que tout ne repose pas sur vous.</p>",
        },
    },
]

# Search snippets: <title> and meta description per page, kept to ~60 / ~155 characters
# so Google shows them in full. The longer "title"/"desc" above stay for the page and guide cards.
SEO = {
    "hallucinaties-lewy-body-dementie": ("Hallucinaties bij Lewy body dementie | Dear Larbi",
        "Ziet je naaste mensen of dieren die er niet zijn? Waarom dit bij Lewy body dementie vaak gebeurt, hoe je rustig reageert en wanneer je de arts belt."),
    "medicijnen-lewy-body-dementie": ("Lewy body dementie en antipsychotica | Dear Larbi",
        "Antipsychotica zoals haloperidol kunnen bij Lewy body dementie heftige reacties geven. Wat families moeten weten en hoe je je naaste beschermt."),
    "onrust-agitatie-dementie": ("Onrust en agressie bij dementie: de oorzaak | Dear Larbi",
        "Plots onrustig, boos of agressief? Vaak zit pijn, een infectie, lawaai of verveling erachter. Zo vind je de oorzaak en zo help je op het moment zelf."),
    "dementie-weigert-wassen": ("Dementie en weigeren te wassen: wat helpt? | Dear Larbi",
        "Je naaste met dementie weigert te douchen of zich te wassen? Waarom dat gebeurt en tips die echt helpen: rust, warmte, privacy en kleine stappen."),
    "wat-is-lewy-body-dementie": ("Wat is Lewy body dementie? Uitleg | Dear Larbi",
        "Lewy body dementie in gewone taal: typische klachten zoals hallucinaties en schommelingen, de diagnose, wat helpt en waar families op letten."),
    "delier-herkennen": ("Delier bij dementie herkennen | Dear Larbi",
        "Plots veel verwarder, suffer of onrustiger? Dat kan een delier zijn: ernstig maar vaak behandelbaar. Zo herken je het en zo handel je snel."),
    "hulp-bij-dementie-belgie": ("Hulp bij dementie in België: waar terecht? | Dear Larbi",
        "Voor families in Vlaanderen en Brussel: de gratis Dementielijn, familiegroepen, praatcafés, expertisecentra, thuiszorg, dagopvang en kortverblijf."),
    "zorgen-voor-jezelf-mantelzorger": ("Mantelzorger bij dementie: zorg voor jezelf | Dear Larbi",
        "Zorgen voor iemand met dementie is zwaar. Waarom zelfzorg geen luxe is, signalen van overbelasting en manieren om op adem te komen."),
    "hallucinations-demence-corps-de-lewy": ("Hallucinations et corps de Lewy : que faire ? | Dear Larbi",
        "Votre proche voit des personnes ou des animaux absents ? Pourquoi c'est fréquent dans la démence à corps de Lewy et comment réagir calmement."),
    "medicaments-demence-corps-de-lewy": ("Corps de Lewy et antipsychotiques | Dear Larbi",
        "Les antipsychotiques comme l'halopéridol peuvent provoquer de fortes réactions dans la démence à corps de Lewy. Comment protéger votre proche."),
    "agitation-demence": ("Agitation et démence : chercher la cause | Dear Larbi",
        "Agité, en colère ou agressif ? Souvent une douleur, une infection, le bruit ou l'ennui en sont la cause. Comment la trouver et que faire sur le moment."),
    "demence-refuse-se-laver": ("Démence et refus de se laver : que faire ? | Dear Larbi",
        "Votre proche atteint de démence refuse la douche ou la toilette ? Pourquoi cela arrive et des conseils qui aident : calme, chaleur, intimité."),
    "demence-a-corps-de-lewy": ("Démence à corps de Lewy : explications | Dear Larbi",
        "La démence à corps de Lewy expliquée simplement : symptômes typiques, diagnostic, ce qui aide et les points d'attention pour les familles."),
    "delirium-reconnaitre": ("Delirium et démence : le reconnaître | Dear Larbi",
        "Soudain beaucoup plus confus, somnolent ou agité ? Cela peut être un delirium : grave mais souvent traitable. Comment le reconnaître et agir vite."),
    "aide-demence-belgique": ("Aide pour la démence en Belgique | Dear Larbi",
        "Pour les familles en Wallonie et à Bruxelles : la ligne gratuite de la Ligue Alzheimer, les Alzheimer Cafés, le répit, les centres de jour."),
    "prendre-soin-de-soi-aidant": ("Aidant et démence : prendre soin de soi | Dear Larbi",
        "Accompagner une personne atteinte de démence est épuisant. Pourquoi prendre soin de soi n'est pas un luxe, les signes d'épuisement et comment souffler."),
}
