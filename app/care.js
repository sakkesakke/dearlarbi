
{
const K='vmn-v2';
const ds=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const today=()=>ds(new Date());
const dayOff=n=>{const d=new Date();d.setDate(d.getDate()-n);return ds(d)};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const $=id=>document.getElementById(id);
const toast=t=>{const e=$('toast');e.textContent=t;e.style.display='block';clearTimeout(e._t);e._t=setTimeout(()=>e.style.display='none',2600)};
const copyText=(t,ok)=>{try{navigator.clipboard.writeText(t).then(()=>toast(ok),()=>toast('Kopiëren lukte niet'))}catch(e){toast('Kopiëren lukte niet')}};

/* ---------- inhoud ---------- */
const AP='Sterke overgevoeligheid voor antipsychotica mogelijk. VERMIJD klassieke antipsychotica zoals haloperidol. Overleg met de behandelend neuroloog.';
const T={
alz:{n:'Ziekte van Alzheimer',d:'De meest voorkomende vorm. Begint meestal met het vergeten van recente dingen, moeite met woorden vinden en de weg kwijtraken. Het verloopt geleidelijk.',k:['Vergeet recente gebeurtenissen en stelt vragen opnieuw','Raakt de weg kwijt, ook op bekende plekken','Moeite met plannen, geld en apparaten','Herinneringen van vroeger blijven lang bewaard'],tips:['Werk met vaste routines en vaste plekken voor spullen','Vraag niet "Weet je nog?"; vertel het gewoon opnieuw','Gebruik herinneringen van vroeger: foto\'s, muziek, verhalen','Regel op tijd een GPS-hulpmiddel en een ID in de jas'],card:'Kan verward lijken, vergeet recente informatie en kan pijn niet altijd goed aangeven. Leg dingen rustig en kort uit.',f:[['herhaal','Steeds dezelfde vraag'],['dwaal','Dwalen of weglopen'],['wan','Beschuldigt (bijv. van stelen)']],s:['herhaal','wan','was','vermist']},
vas:{n:'Vasculaire dementie',d:'Ontstaat door schade aan bloedvaten in de hersenen, bijvoorbeeld na (kleine) beroertes. Gaat vaak stapsgewijs achteruit: een tijd stabiel, dan ineens slechter.',k:['Trager denken en moeite met concentratie','Achteruitgang in stappen, soms plotseling','Stemmingswisselingen, somberheid, snel huilen of lachen','Soms problemen met lopen of plassen'],tips:['Geef extra tijd: wacht op het antwoord','Bloeddruk, suiker en cholesterol goed laten behandelen','Blijf samen bewegen en niet roken','Ken de signalen van een nieuwe beroerte'],card:'Verhoogd risico op een (nieuwe) beroerte. Bij plotseling scheef gezicht, zwakke arm of onduidelijke spraak: direct spoedhulp.',f:[['tia','Plots scheef gezicht, zwakke arm of spraak'],['emo','Huilen of lachen zonder reden'],['somber','Somber']],s:['beroerte','emo']},
lbd:{n:'Lewy body dementie',d:'Eiwitophopingen (Lewy-lichaampjes) in de hersencellen. Kenmerkend zijn sterk wisselende alertheid, levendige hallucinaties, parkinsonverschijnselen en dromen uitbeelden in de slaap.',k:['Goede en slechte dagen of uren wisselen sterk','Levendige visuele hallucinaties','Stijfheid, traag bewegen, vallen','Dromen uitbeelden; duizelig bij opstaan'],tips:['Een dagboek helpt de arts de wisselingen te zien','Veel licht, weinig schaduwen en drukke patronen','Altijd de alarmkaart bij je: risico bij antipsychotica','Sta op in stappen tegen duizeligheid'],card:AP,f:[['hall','Zag dingen die er niet zijn'],['herken','Herkende iemand niet'],['suf','Overdag veel slapen'],['duizel','Duizelig bij opstaan'],['droom','Dromen uitbeelden']],s:['hall','herken','fluct','droom','duizel','slik']},
pdd:{n:'Parkinsondementie',d:'Dementie bij iemand die al langer de ziekte van Parkinson heeft. Lijkt sterk op Lewy body dementie: aandacht, traagheid, hallucinaties en vallen.',k:['Trager denken en moeite met aandacht','Hallucinaties, vaak \'s avonds','Vallen, stijfheid en slikproblemen','Wisselende alertheid'],tips:['Parkinsonmedicijnen precies op tijd geven','Altijd de alarmkaart bij je: risico bij antipsychotica','Logopedist bij slikproblemen, fysiotherapeut tegen vallen','Rustig tempo; één opdracht tegelijk'],card:AP+' Parkinsonmedicatie (levodopa) moet precies op tijd gegeven worden, ook in het ziekenhuis.',f:[['hall','Zag dingen die er niet zijn'],['off','Medicijn te laat / stijf'],['duizel','Duizelig bij opstaan'],['droom','Dromen uitbeelden']],s:['levo','hall','herken','fluct','duizel','slik']},
ftd:{n:'Frontotemporale dementie (FTD)',d:'Treft de voorste delen van de hersenen. Begint vaak tussen 45 en 65 jaar, met veranderingen in gedrag, persoonlijkheid of taal. Het geheugen blijft vaak lang redelijk.',k:['Ontremd of ongepast gedrag, weinig inlevingsvermogen','Initiatiefverlies en onverschilligheid','Veranderd eetgedrag, veel zoet','Bij de taalvariant: woorden vinden of begrijpen wordt moeilijk'],tips:['Het gedrag is de ziekte, niet de persoon. Neem het niet persoonlijk','Bescherm geld: volmacht, limieten, geen telefoonverkoop','Structuur en vaste routines geven rust','Zoek hulp met ervaring met jonge mensen met dementie'],card:'Gedrag kan ongepast of ontremd lijken: dit komt door de ziekte. Spreek rustig en kort. Ziekte-inzicht ontbreekt vaak.',f:[['ontrem','Ongepast of ontremd gedrag'],['eten','Veranderd eetgedrag'],['apathie','Geen initiatief'],['geld','Geld uitgegeven of opgelicht']],s:['ontrem','eten','geld','apathie']},
mix:{n:'Gemengd of nog onbekend',d:'Vaak spelen meerdere oorzaken tegelijk, bijvoorbeeld Alzheimer en vasculaire schade. Of de diagnose is nog niet gesteld. De algemene tips helpen altijd.',k:['Geheugen- en denkproblemen','Veranderingen in gedrag of stemming','Moeite met dagelijkse taken'],tips:['Vraag de huisarts om onderzoek naar de oorzaak','Houd een dagboek bij; dat helpt bij de diagnose','Zorg voor rust, routine en goed licht'],card:'Heeft dementie. Kan verward lijken en pijn niet altijd goed aangeven. Bij plotselinge verwardheid: denk aan een delier (infectie, medicijnen, uitdroging).',f:[['herhaal','Steeds dezelfde vraag'],['dwaal','Dwalen of weglopen']],s:['herhaal','vermist']}};
const CF=[['angst','Angst of onrust'],['stoel','Geen stoelgang (2 dagen of meer)'],['pijn','Tekenen van pijn'],['slaap','Onrustige nacht'],['val','Val of bijna-val'],['eetweinig','Weinig gegeten of gedronken'],['nieuw','Nieuw medicijn']];
const SIT={
hall:['Ziet dingen die er niet zijn',['Blijf rustig en ga niet in discussie: voor hem of haar is het echt.','Vraag of het eng is. Zo niet, dan hoeft er vaak niets te gebeuren.','Erken het gevoel: "Ik zie het niet, maar ik geloof dat jij het ziet. Ik blijf bij je."','Doe meer licht aan; kijk naar schaduwen, jassen aan de kapstok, drukke patronen of spiegels.','Bied afleiding of ga samen naar een andere kamer.','Nieuw, vaker of angstig? Bel de arts. Geef nooit zomaar een kalmeringsmiddel of antipsychoticum: laat de alarmkaart zien.']],
herken:['Herkent mij niet of denkt dat ik een ander ben',['Dit kan bij de ziekte horen. Het zegt niets over jullie band.','Probeer niet te overtuigen of te corrigeren.','Loop even weg en kom terug. Groet al vanuit de gang met je stem en noem je naam: een stem wordt vaak beter herkend dan een gezicht.','Gebruik "Wie is wie" op het scherm Vandaag.']],
fluct:['Opeens veel suffer of verwarder dan gisteren',['Schommelingen horen bij deze ziekte en kunnen uren tot dagen duren.','Maar is het veel erger dan normaal? Denk aan infectie, te weinig drinken, verstopping, pijn of een nieuw medicijn: bel dezelfde dag de arts.','Op een slechte dag: weinig vragen, veel rust, plannen verschuiven.','Noteer het in het dagboek.']],
droom:['Slaat, schopt of roept in de slaap',['Dit heet REM-slaapgedragsstoornis: dromen worden uitgebeeld.','Wek niet door vast te pakken. Spreek rustig, van een afstandje.','Maak het bed veilig: laag bed, nachtkastje en scherpe dingen weg. Soms is apart slapen veiliger.','Bespreek het met de neuroloog; er zijn behandelingen.']],
duizel:['Duizelig bij het opstaan',['De bloeddruk kan bij opstaan sterk dalen.','Sta op in stappen: liggen, dan zitten en even wachten, dan staan.','Drink genoeg verspreid over de dag, tenzij de arts iets anders zegt.','Laat de bloeddruk liggend én staand meten.']],
slik:['Verslikt zich',['Eet rechtop, met kleine hapjes, rustig en zonder afleiding.','Blijf na het eten nog 20 minuten rechtop zitten.','Vaak hoesten bij eten of drinken, of een longontsteking gehad? Vraag om een logopedist.']],
levo:['Parkinsonmedicijn is te laat of vergeten',['Geef de dosis zodra je het merkt, tenzij de volgende al bijna moet. Twijfel? Bel de apotheek.','Bij opname: zeg meteen dat levodopa precies op tijd moet en neem de eigen medicijnen mee.','Zet een wekker of medicijndispenser op de vaste tijden.']],
herhaal:['Stelt steeds dezelfde vraag',['Antwoord rustig en kort, alsof het de eerste keer is.','Schrijf het antwoord op een groot briefje of whiteboard ("Vandaag komt Sara om 14.00 uur").','Vaak zit er onrust achter: vraag naar het gevoel ("Ben je ongerust over iets?").','Even weglopen om op adem te komen is ook goed.']],
wan:['Beschuldigt iemand van stelen',['Ga niet in discussie; het voelt voor hem of haar echt.','Help zoeken en zeg: "Vervelend dat je het kwijt bent. Ik help je zoeken."','Ken de vaste verstopplekken; leg reservesleutels en -portemonnee klaar.','Wordt het heftig of angstig? Bespreek het met de arts.']],
was:['Weigert zich te wassen of aan te kleden',['Kies het beste moment van de dag en dwing niet.','Maak de badkamer warm en zorg voor privacy; een handdoek over de schouders.','Leg kleren klaar in de juiste volgorde.','Eén stap tegelijk benoemen. Lukt het niet? Later opnieuw, of iemand anders laten helpen.']],
vermist:['Is weggelopen of vermist',['Zoek kort in huis en direct om het huis, maar wacht niet lang.','Bel de politie of het noodnummer en zeg dat het om iemand met dementie gaat.','Geef een recente foto en beschrijving van de kleding.','Denk aan oude adressen: vroeger huis, werk, kerk of moskee, favoriete winkel.','Voorkom het: GPS-hulpmiddel, ID in jas, buren inlichten.']],
beroerte:['Plotseling scheef gezicht, zwakke arm of onduidelijke spraak',['Dit kan een beroerte zijn. Bel direct het noodnummer.','Noteer hoe laat het begon: dat bepaalt de behandeling.','Geef niets te eten of te drinken.']],
emo:['Huilt of lacht ineens zonder reden',['Dit kan door de hersenschade komen en hoeft niet te betekenen dat iemand zo voelt.','Blijf rustig, leid af en praat over iets anders.','Komt het vaak voor of is iemand ook somber? Bespreek het met de arts; er is behandeling.']],
ontrem:['Doet ongepast in het openbaar',['Blijf kalm, corrigeer niet hard; neem je naaste rustig mee naar een stillere plek.','Draag een kaartje bij je: "Mijn naaste heeft dementie. Dank voor uw begrip."','Vermijd situaties die het uitlokken; houd uitjes kort.','Bespreek terugkerend gedrag met de specialist of een gedragsdeskundige.']],
eten:['Eet te veel, alleen zoet of steeds hetzelfde',['Leg kleine porties op tafel en zet snoep uit het zicht.','Vaste eetmomenten; gezonde snacks binnen handbereik.','Let op verslikken bij schrokken: snijd eten in kleine stukjes.']],
geld:['Geeft geld uit of wordt opgelicht',['Regel een (bank)volmacht en lagere limieten.','Zet het telefoonnummer op een bel-me-niet-lijst en blokkeer onbekende bellers.','Een kleine portemonnee met weinig contant geld.','Bespreek met de bank of een notaris wat er nodig is.']],
apathie:['Doet niets meer uit zichzelf',['Dit is de ziekte, geen luiheid of onwil.','Begin samen: "Kom, we gaan de tafel dekken," in plaats van een vraag.','Kies simpele, vertrouwde activiteiten en vaste tijden.']],
avond:['Onrustig of angstig, vooral in de avond',['Check de basis: pijn, honger, dorst, toilet, te warm of te koud.','Minder prikkels: tv uit, rustige muziek, licht aan vóór het donker wordt.','Praat zacht, in korte zinnen, één ding tegelijk.','Gebruik samen de knop "Ik voel me onrustig" of "Muziek van vroeger".']],
delier:['Plotseling veel verwarder (binnen uren of dagen)',['Dit kan een delier zijn: een acute verwardheid door bijvoorbeeld een infectie, uitdroging, verstopping, pijn of medicijnen.','Bel dezelfde dag de (huis)arts.','Blijf erbij, zorg voor licht overdag en een bril en hoorapparaat in.']],
val:['Is gevallen',['Til niet meteen op. Kijk eerst: pijn, hoofd gestoten, aanspreekbaar?','Hoofdletsel, niet kunnen staan of gebruikt bloedverdunners? Bel de arts of het noodnummer.','Noteer de val en wat eraan voorafging.','Vraag om een fysio- of ergotherapeut om nieuwe vallen te voorkomen.']],
naarhuis:['Wil "naar huis", terwijl hij of zij thuis is',['"Thuis" is vaak een gevoel van veiligheid, niet een adres.','Vraag ernaar: "Vertel eens over thuis." Praat over het ouderlijk huis.','Bied troost en iets vertrouwds: thee, muziek, een fotoalbum.','Een korte wandeling kan helpen; kom samen weer "thuis".']],
zh:['Moet naar het ziekenhuis of de spoedeisende hulp',['Neem de alarmkaart, de medicijnlijst en het dagboekoverzicht mee.','Zeg meteen welke vorm van dementie het is en wat het personeel moet weten.','Vraag of je erbij mag blijven; een vertrouwd gezicht voorkomt verwarring.','Vraag de arts of apotheker welke medicijnen verwarring kunnen verergeren.']],
op:['Ik kan het niet meer',['Je hoeft dit niet alleen te doen.','Bel vandaag een hulplijn (zie Meer, Hulplijnen).','Vraag de huisarts om een zorgcoördinator en om respijtzorg.','Zet concrete taken bij Familie en stuur een kant-en-klaar bericht.']]};
const COMMON_S=['avond','delier','naarhuis','val','zh','op'];

/* hulplijnen: gecontroleerd in november 2026. Landen zonder gecontroleerde lijn tonen alleen het noodnummer en de hulp in de app. */
const C={
be:['België','112',[['Dementielijn (Alzheimer Liga Vlaanderen), gratis','0800 88 100'],['Ligue Alzheimer (Wallonië en Brussel), gratis, 24 uur','0800 15 225'],['Tele-Onthaal, luisterlijn dag en nacht','106'],['LEIF, wilsverklaring en levenseinde','078 15 11 55']]],
nl:['Nederland','112',[['DementieLijn (Alzheimer Nederland), gratis','0800 5088'],['Mantelzorglijn','030 760 60 55']]],
de:['Duitsland','112',[['Alzheimer-Telefon (Deutsche Alzheimer Gesellschaft)','030 259 37 95 14']]],
ch:['Zwitserland','144',[['Alzheimer-Telefon (Alzheimer Schweiz), DE/FR/IT','058 058 80 00']]],
fr:['Frankrijk','15',[['France Alzheimer, nationaal nummer','01 42 97 52 41'],['Avec nos proches (mantelzorgers)','01 84 72 94 72']]],
it:['Italië','112',[['Pronto Alzheimer (Federazione Alzheimer Italia)','02 809767']]],
uk:['Verenigd Koninkrijk','999',[['Alzheimer\'s Society Dementia Support Line','0333 150 3456'],['Dementia UK Admiral Nurse Helpline','0800 888 6678'],['Alzheimer Scotland, 24 uur','0808 808 3000'],['Wales Dementia Helpline, 24 uur','0808 808 2235']]],
ie:['Ierland','112',[['Alzheimer Society of Ireland','1800 341 341'],['Family Carers Ireland','1800 24 07 24']]],
no:['Noorwegen','113',[['Demenslinjen (Nasjonalforeningen)','23 12 00 40']]],
dk:['Denemarken','112',[['Demenslinien (Alzheimerforeningen)','58 50 58 50'],['Ældre Sagen Rådgivning','70 89 00 81']]],
us:['Verenigde Staten','911',[['Alzheimer\'s Association, 24/7','800 272 3900'],['Alzheimer\'s Foundation of America','866 232 8484'],['Lewy Line (Lewy Body Dementia Association)','800 539 9767']]],
ca:['Canada','911',[['Alzheimer Society of Canada, informatie en doorverwijzing','1 855 705 4636']]],
au:['Australië','000',[['National Dementia Helpline, 24 uur','1800 100 500'],['Dementia Support Australia, 24 uur','1800 699 799']]],
za:['Zuid-Afrika','10177',[['Alzheimer\'s South Africa','0860 102 681']]],
in:['India','112',[['ARDSI dementia helpline','98461 98471'],['Elder Line (senioren)','14567']]],
il:['Israël','101',[['Nationaal Alzheimer-callcenter (Bituah Leumi), 24/7','03 559 9333']]],
ma:['Marokko','15',[['AMAMA, Association Marocaine Alzheimer (Casablanca)','0666 90 94 22']]],
at:['Oostenrijk','144',[]],es:['Spanje','112',[]],pt:['Portugal','112',[]],lu:['Luxemburg','112',[]],se:['Zweden','112',[]],fi:['Finland','112',[]],is:['IJsland','112',[]],pl:['Polen','112',[]],cz:['Tsjechië','112',[]],sk:['Slowakije','112',[]],hu:['Hongarije','112',[]],ro:['Roemenië','112',[]],bg:['Bulgarije','112',[]],gr:['Griekenland','112',[]],hr:['Kroatië','112',[]],si:['Slovenië','112',[]],ee:['Estland','112',[]],lv:['Letland','112',[]],lt:['Litouwen','112',[]],mt:['Malta','112',[]],cy:['Cyprus','112',[]],
tr:['Turkije','112',[]],ua:['Oekraïne','103',[]],rs:['Servië','194',[]],ba:['Bosnië en Herzegovina','124',[]],al:['Albanië','127',[]],
dz:['Algerije','14',[]],tn:['Tunesië','190',[]],eg:['Egypte','123',[]],sa:['Saoedi-Arabië','997',[]],ae:['Verenigde Arabische Emiraten','998',[]],qa:['Qatar','999',[]],kw:['Koeweit','112',[]],jo:['Jordanië','911',[]],lb:['Libanon','140',[]],
sn:['Senegal','15',[]],ng:['Nigeria','112',[]],gh:['Ghana','112',[]],ke:['Kenia','112',[]],
mx:['Mexico','911',[]],br:['Brazilië','192',[]],ar:['Argentinië','107',[]],cl:['Chili','131',[]],co:['Colombia','123',[]],pe:['Peru','106',[]],sr:['Suriname','115',[]],cw:['Curaçao','912',[]],aw:['Aruba','911',[]],
jp:['Japan','119',[]],kr:['Zuid-Korea','119',[]],cn:['China','120',[]],tw:['Taiwan','119',[]],hk:['Hongkong','999',[]],pk:['Pakistan','1122',[]],bd:['Bangladesh','999',[]],id:['Indonesië','119',[]],ph:['Filipijnen','911',[]],th:['Thailand','1669',[]],my:['Maleisië','999',[]],sg:['Singapore','995',[]],vn:['Vietnam','115',[]],nz:['Nieuw-Zeeland','111',[]],
xx:['Ander land','112',[]]};
const CO=['be','nl',...Object.keys(C).filter(k=>!['be','nl','xx'].includes(k)).sort((a,b)=>C[a][0].localeCompare(C[b][0],'nl')),'xx'];

const MUS={nl:['Nederlands en Vlaams',{1950:['Johnny Jordaan','Willy Alberti','Bobbejaan Schoepen','Eddy Christiani'],1960:['Wim Sonneveld','Will Tura','Boudewijn de Groot','Ramses Shaffy'],1970:['Conny Vandenbos','Herman van Veen','Rob de Nijs','Liesbeth List'],1980:['André Hazes','Doe Maar','Benny Neyman','Clouseau'],1990:['Marco Borsato','Frans Bauer','De Dijk','K3']}],
int:['Internationaal (Engels)',{1950:['Elvis Presley','Frank Sinatra','Doris Day','Nat King Cole'],1960:['The Beatles','Ray Charles','Dusty Springfield','The Shadows'],1970:['ABBA','Bee Gees','Elton John','Demis Roussos'],1980:['Michael Jackson','Whitney Houston','Queen','Lionel Richie'],1990:['Celine Dion','Bryan Adams','Phil Collins','Tina Turner']}],
fr:['Frans',{1950:['Édith Piaf','Charles Trenet','Yves Montand','Dalida'],1960:['Charles Aznavour','Jacques Brel','Salvatore Adamo','Françoise Hardy'],1970:['Joe Dassin','Claude François','Mireille Mathieu','Michel Sardou'],1980:['Jean-Jacques Goldman','Patricia Kaas','Daniel Balavoine','Francis Cabrel'],1990:['Céline Dion','Patrick Bruel','Florent Pagny','Mylène Farmer']}],
ar:['Arabisch en Marokkaans',{1950:['Oum Kalthoum','Mohammed Abdel Wahab','Farid al-Atrash','Abdelwahab Agoumi'],1960:['Abdel Halim Hafez','Fairuz','Oum Kalthoum','Ahmed El Bidaoui'],1970:['Nass El Ghiwane','Abdelwahab Doukkali','Warda','Jil Jilala'],1980:['Abdelhadi Belkhayat','Samira Said','Naima Samih','Najat Aatabou'],1990:['Cheb Khaled','Cheb Mami','Najat Aatabou','Kadim Al Sahir']}],
de:['Duits',{1950:['Freddy Quinn','Caterina Valente','Peter Alexander','Conny Froboess'],1960:['Roy Black','Heintje','Peter Alexander','Drafi Deutscher'],1970:['Udo Jürgens','Heino','Katja Ebstein','Howard Carpendale'],1980:['Nena','Wolfgang Petry','Herbert Grönemeyer','Nicole'],1990:['Andrea Berg','Die Prinzen','Wolfgang Petry','Pur']}],
tr:['Turks',{1950:['Zeki Müren','Müzeyyen Senar','Hamiyet Yüceses','Safiye Ayla'],1960:['Zeki Müren','Ajda Pekkan','Erol Büyükburç','Emel Sayın'],1970:['Barış Manço','Ajda Pekkan','Cem Karaca','Orhan Gencebay'],1980:['İbrahim Tatlıses','Sezen Aksu','Müslüm Gürses','Kayahan'],1990:['Tarkan','Sezen Aksu','Ferdi Tayfur','Ebru Gündeş']}]};

const ASKS=['Kun jij deze week één middag bij {n} zijn, zodat ik even kan rusten? Welke dag past jou?','Wil jij {n} volgende week naar de afspraak bij de dokter brengen? Ik stuur je de tijd.','Kun jij deze week een keer koken of boodschappen doen voor ons? Dat zou enorm helpen.','Bel je {n} deze week even? Een vertrouwde stem doet goed, ook als het gesprek kort is.','Ik merk dat ik moe word. Kunnen we samen bespreken hoe we de zorg verdelen?'];
const OFFERS=[['Een vaste dag','Elke week op dezelfde dag een paar uur komen. Voorspelbaar en een echte rustpauze.'],['Eten brengen','Een maaltijd voor twee dagen. Geen vragen, gewoon brengen.'],['Rijden','Naar de dokter, de kapper of de dagbesteding.'],['Administratie','Post, rekeningen, formulieren, aanvragen bij de gemeente of het ziekenfonds.'],['Bellen met de mantelzorger','Vraag niet alleen hoe het met de patiënt gaat, maar ook: "Hoe gaat het met jóu?"'],['Muziek en foto\'s','Een afspeellijst maken of een fotoboek met namen erbij.'],['Een nacht overnemen','Blijven slapen zodat de mantelzorger één nacht doorslaapt.'],['Klusjes','Lampjes, handgrepen, losse kleden weg: de checklist Veilig thuis.']];

const HOME=[['Wanneer is het tijd?',['Als het thuis niet meer veilig is: weglopen, vallen, gas, nachten.','Als de mantelzorger opbrandt. Dat is een geldige reden, geen falen.','Bespreek het op tijd met de huisarts of zorgcoördinator; er zijn vaak wachtlijsten.']],
['Een goed huis kiezen',['Bezoek er meerdere en kijk hoe het personeel met bewoners praat.','Vraag naar kleine groepen, vaste gezichten en vrije bezoektijden.','Vraag naar ervaring met deze vorm van dementie (bijv. medicijnbeleid bij Lewy body, of jonge bewoners bij FTD).','Vraag hoe ze met onrust omgaan: eerst aandacht en activiteiten, niet eerst medicijnen of vastzetten.','Is er een tuin, dagbesteding, muziek, ruimte om te wandelen?']],
['De verhuizing',['Neem vertrouwde spullen mee: eigen stoel, deken, foto\'s, klok, muziek.','Geef het personeel het blad "Dit ben ik" (hieronder).','De eerste weken zijn vaak moeilijk; dat wordt meestal beter.','Spreek af wie wanneer komt, zodat het niet op één persoon terechtkomt.']],
['Goed bezoek',['Kort en vaak is beter dan lang en zelden.','Doe samen iets: muziek, handmassage, fotoboek, wandelen, samen eten.','Niet testen ("Weet je wie ik ben?"); noem je naam bij binnenkomst.','Neem kort en rustig afscheid, zonder lang uitstel.']],
['Samenwerken met het personeel',['Vraag om één vaste contactpersoon.','Ga naar de zorgplanbespreking en neem het dagboek mee.','Deel wat werkt en wat onrustig maakt.','Bij zorgen: eerst bespreken, daarna eventueel de klachtenregeling.']]];
const PF=[['pNaam','Hoe wil ik genoemd worden?'],['pLeven','Mijn leven in het kort (werk, gezin, waar ik woonde)'],['pGewoon','Mijn gewoontes (opstaan, eten, geloof, bad of douche)'],['pRust','Wat mij rustig maakt'],['pOnrust','Wat mij onrustig of bang maakt'],['pMuz','Mijn lievelingsmuziek'],['pEten','Wat ik lekker en niet lekker vind']];

const SAFE=['Veel en gelijkmatig licht, zonder harde schaduwen','Nachtlampjes op de route van bed naar toilet','Losse kleden en snoeren weg','Steunbeugels bij toilet en douche, douchestoel','Drukke patronen (behang, vloerkleed) vervangen of afdekken','Spiegels en donkere ramen afdekken als ze verwarren','Laag bed; nachtkastje niet vlak naast het hoofd','Stoel met armleuningen om veilig op te staan','Gas, messen en schoonmaakmiddelen beveiligd','Medicijnen achter slot; alleen de dosis van vandaag in zicht','Naam, adres en telefoonnummer in jas en portemonnee','Rookmelder; eventueel deur- of bedsensor'];
const TOOLS=[['Dagklok of kalenderklok','Toont dag, dagdeel en datum in grote letters.'],['Medicijndispenser met alarm','Geeft op tijd de juiste dosis en waarschuwt familie als er iets niet gepakt is.'],['GPS-horloge of telefoon met geofence','Melding als iemand een ingesteld gebied verlaat.'],['Fototelefoon','Knoppen met foto\'s van naasten in plaats van cijfers.'],['Alarmknop met valdetectie','Om hals of pols; belt een meldkamer of familie.'],['Bewegingsmelder met nachtlampje','Licht gaat vanzelf aan bij uit bed stappen.'],['Bed- of deursensor','Waarschuwt de mantelzorger \'s nachts, zodat die zelf kan slapen.'],['Eenvoudige muziekspeler','Eén knop, de eigen muziek van vroeger.'],['Tablet die automatisch opneemt','Videobellen met familie op afstand zonder te hoeven tikken.'],['Robotdier of knuffeldier','Kan troost en rust geven in een later stadium.']];
const PRO=[['Gratis',['Dagklok, rustscherm, muziek van vroeger','Dagboek en overzicht voor de arts','Wat nu? voor elke vorm','Alarmkaart, hulplijnen, checklists','Gegevens op één toestel'],0],
['Pro voor families',['Eén gedeelde familie-omgeving: iedereen ziet dagboek, taken en medicijnen','Herinneringen op de telefoon voor medicijnen en afspraken','AI-hulp 24/7: beschrijf wat er gebeurt en krijg stap-voor-stap advies, afgestemd op de vorm en het dagboek','AI-samenvatting voor de arts en signalen zoals "mogelijk infectie: sinds 2 dagen veel suffer"','Levensboek met foto\'s, stem en verhalen','Koppeling met muziekdiensten, valdetectie en GPS'],1],
['Pro voor zorgverleners',['Meerdere cliënten, voor verpleeghuis, thuiszorg of casemanager','Delen met familie, met toestemming','"Dit ben ik"-profielen voor het hele team','Overdracht en rapportages met AI-ondersteuning'],1]];

/* ---------- staat ---------- */
const sample=[[1,4,['angst'],'Was \'s avonds onrustig, kalmeerde bij muziek.'],[2,2,['slaap'],'Heel moe, sliep veel overdag.'],[3,3,[],''],[4,4,[],''],[5,5,[],'Goede dag, samen gewandeld.'],[6,2,['angst'],'Wilde steeds naar huis.'],[7,3,['val'],'Bijna gevallen in de gang.'],[9,4,[],''],[10,3,['slaap'],'']].map(([o,a,f,n])=>({d:dayOff(o),a,f,n,s:1}));
const def={setup:false,plang:'nl',type:'lbd',ctry:'be',home:'thuis',birth:'1945',mreg:'nl',name:'Papa',carer:'Sara',phone:'06 1234 5678',people:[{n:'Sara',r:'je dochter'},{n:'Tom',r:'je zoon'},{n:'Annie',r:'je vrouw'},{n:'Dokter Peters',r:'de huisarts'}],
program:[{t:'08:30',w:'Opstaan en ontbijt'},{t:'10:00',w:'Koffie met Annie'},{t:'11:00',w:'Korte wandeling'},{t:'12:30',w:'Warm eten'},{t:'14:00',w:'Rusten'},{t:'16:00',w:'Muziek luisteren'},{t:'18:00',w:'Avondeten'},{t:'21:30',w:'Naar bed'}],
meds:[{t:'08:00',n:'Ochtendmedicatie (voorbeeld)'},{t:'20:00',n:'Avondmedicatie (voorbeeld)'}],medDone:{},medDate:'',
tasks:[{w:'Dinsdag boodschappen',who:'Tom',done:false},{w:'Medicijnen ophalen bij apotheek',who:'Sara',done:true},{w:'Zaterdagmiddag oppassen zodat mama kan rusten',who:'Lies',done:false}],
log:sample,card:{adres:'',arts:'',meds:''},safe:{},big:false,prof:{}};
// Never replace stored language choices or infer a country from a language.
const requestedLanguage = new URLSearchParams(location.search).get('lang');
const supported = ['nl','fr','en','ar','de','es','tr'];
let saved = {};
try { saved = JSON.parse(localStorage.getItem(K) || '{}') || {}; } catch {}
let preferred = requestedLanguage;
if (!supported.includes(preferred)) {
  try { preferred = localStorage.getItem('dl-lang'); } catch {}
}
if (!supported.includes(preferred)) preferred = navigator.language.split('-')[0];
if (!supported.includes(preferred)) preferred = 'nl';
let S = Object.assign({}, def, saved);
if (!saved.flang) S.flang = saved.setup ? 'nl' : preferred;
if (!saved.plang) S.plang = S.flang;
// Store only a new visitor's UI preference, never a sample care record.
if (!saved.flang && !saved.setup) {
  try { localStorage.setItem('dl-lang', S.flang); } catch {}
}
if(!T[S.type])S.type='mix';if(!C[S.ctry])S.ctry='xx';
const saveLocal = () => {
  const warning = $('storageFailure');
  try {
    const record = {...S};
    if (window.__shared) { delete record.msgs; delete record.book; }
    localStorage.setItem(K,JSON.stringify(record));
    warning.hidden = true;
    return true;
  } catch {
    const copy = {
      nl:'Wijzigingen zijn niet op dit apparaat opgeslagen. Controleer de browseropslag voordat je de app sluit.',
      en:'Changes were not saved on this device. Check browser storage before closing the app.',
      fr:'Modifications non enregistrées sur cet appareil. Vérifiez le stockage du navigateur avant de fermer l’application.',
      ar:'لم تُحفظ التغييرات على هذا الجهاز. تحقق من مساحة تخزين المتصفح قبل إغلاق التطبيق.'
    };
    warning.textContent = copy[S.flang] || copy.en;
    warning.hidden = false;
    return false;
  }
};
const save=()=>{const stored=saveLocal();if(typeof window.__qs==='function')window.__qs();return stored};

/* ---------- navigatie ---------- */
const V=[['vandaag','Vandaag','<circle cx="12" cy="12" r="5"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/>'],['medicatie','Medicijn','<rect x="4" y="9" width="16" height="7" rx="3.5" transform="rotate(-35 12 12)"/><path d="M10 8.5l4 7"/>'],['dagboek','Dagboek','<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>'],['watnu','Wat nu?','<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .8-1 1.5M12 17h0"/>'],['gids','Gids','<path d="M4 5c3-1 5-1 8 1 3-2 5-2 8-1v14c-3-1-5-1-8 1-3-2-5-2-8-1z"/><path d="M12 6v14"/>'],['familie','Familie','<circle cx="8" cy="8" r="3"/><circle cx="16" cy="9" r="2.5"/><path d="M3 20c0-3 2.5-5 5-5s5 2 5 5M13 20c0-2.5 1.5-4 3-4s4 1.5 4 4"/>'],['meer','Meer','<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>']];
const ALLV=['vandaag','boek','medicatie','dagboek','watnu','gids','familie','meer','instellen','muziek'];
$('nav').innerHTML=V.map(([id,l,p])=>`<a href="#${id}" data-v="${id}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">${p}</svg>${l}</a>`).join('');
const route=()=>{const h=(location.hash||'#vandaag').slice(1);const v=ALLV.includes(h)?h:'vandaag';document.querySelectorAll('.view').forEach(s=>s.classList.toggle('on',s.id==='v-'+v));const nv=v==='instellen'?'meer':(v==='muziek'||v==='boek')?'vandaag':v;document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.v===nv));document.querySelectorAll('nav a').forEach(a=>{
  if(a.dataset.v===nv) a.setAttribute('aria-current','page');
  else a.removeAttribute('aria-current');
});
if(v==='instellen')fillSettings();
if(v==='gids' && !$('gids').childElementCount) renderGuide();
if(v==='muziek') renderMusic();
if(v==='meer') renderQR();
window.scrollTo(0,0)};
addEventListener('hashchange',route);

/* ---------- vandaag (in de taal van de patiënt) ---------- */
const PL={
nl:['Nederlands','nl-BE',['Het is ochtend','Het is middag','Het is avond','Het is nacht'],['Ochtend','Middag','Avond'],{book:"Herinneringen",msgs:"Berichten van de familie",ask:"Stel een vraag",listen:"Ik luister…",meds:"Tijd voor de medicijnen",call:'Bel {n}',calm:'Ik voel me onrustig',music:'Muziek van vroeger',big:'Grotere letters',small:'Gewone letters',day:'Mijn dag',who:'Wie is wie',now:'nu',safe:'{n}, je bent veilig. {c} weet waar je bent en komt naar je toe.',breathe:'Adem mee met de cirkel. In als hij groter wordt, uit als hij kleiner wordt.',ok:'Het gaat weer',read:'Lees voor',at:'Om {t} uur: {w}'}],
fr:['Français','fr-BE',["C'est le matin","C'est l'après-midi","C'est le soir","C'est la nuit"],['Matin','Après-midi','Soir'],{book:"Souvenirs",msgs:"Messages de la famille",ask:"Poser une question",listen:"J'écoute…",meds:"C'est l'heure des médicaments",call:'Appeler {n}',calm:"J'ai besoin de calme",music:"Musique d'autrefois",big:'Texte plus grand',small:'Texte normal',day:'Ma journée',who:'Qui est qui',now:'maintenant',safe:'{n}, vous êtes en sécurité. {c} sait où vous êtes et vient vous voir.',breathe:'Respirez avec le cercle. Inspirez quand il grandit, expirez quand il rétrécit.',ok:'Ça va mieux',read:'Lire à voix haute',at:'À {t} : {w}'}],
en:['English','en-GB',['It is morning','It is afternoon','It is evening','It is night'],['Morning','Afternoon','Evening'],{book:"Memories",msgs:"Messages from family",ask:"Ask a question",listen:"I'm listening…",meds:"Time for your medicine",call:'Call {n}',calm:'I feel restless',music:'Music from the old days',big:'Larger text',small:'Normal text',day:'My day',who:'Who is who',now:'now',safe:'{n}, you are safe. {c} knows where you are and is coming to you.',breathe:'Breathe with the circle. In as it grows, out as it shrinks.',ok:"I'm better now",read:'Read aloud',at:'At {t}: {w}'}],
de:['Deutsch','de-DE',['Es ist Morgen','Es ist Nachmittag','Es ist Abend','Es ist Nacht'],['Morgen','Nachmittag','Abend'],{book:"Erinnerungen",msgs:"Nachrichten der Familie",ask:"Eine Frage stellen",listen:"Ich höre zu…",meds:"Zeit für die Medikamente",call:'{n} anrufen',calm:'Ich bin unruhig',music:'Musik von früher',big:'Größere Schrift',small:'Normale Schrift',day:'Mein Tag',who:'Wer ist wer',now:'jetzt',safe:'{n}, du bist in Sicherheit. {c} weiß, wo du bist, und kommt zu dir.',breathe:'Atme mit dem Kreis. Ein, wenn er größer wird, aus, wenn er kleiner wird.',ok:'Es geht wieder',read:'Vorlesen',at:'Um {t} Uhr: {w}'}],
es:['Español','es-ES',['Es por la mañana','Es por la tarde','Es por la noche','Es de noche'],['Mañana','Tarde','Noche'],{book:"Recuerdos",msgs:"Mensajes de la familia",ask:"Hacer una pregunta",listen:"Te escucho…",meds:"Es la hora de las medicinas",call:'Llamar a {n}',calm:'Necesito calma',music:'Música de antes',big:'Letra más grande',small:'Letra normal',day:'Mi día',who:'Quién es quién',now:'ahora',safe:'{n}, estás a salvo. {c} sabe dónde estás y viene a verte.',breathe:'Respira con el círculo. Inhala cuando crece, exhala cuando se encoge.',ok:'Ya estoy mejor',read:'Leer en voz alta',at:'A las {t}: {w}'}],
it:['Italiano','it-IT',['È mattina','È pomeriggio','È sera','È notte'],['Mattina','Pomeriggio','Sera'],{book:"Ricordi",msgs:"Messaggi della famiglia",ask:"Fai una domanda",listen:"Ti ascolto…",meds:"È l'ora delle medicine",call:'Chiama {n}',calm:'Ho bisogno di calma',music:'Musica di una volta',big:'Testo più grande',small:'Testo normale',day:'La mia giornata',who:'Chi è chi',now:'ora',safe:'{n}, sei al sicuro. {c} sa dove sei e sta arrivando.',breathe:'Respira con il cerchio. Inspira quando si allarga, espira quando si restringe.',ok:'Ora va meglio',read:'Leggi ad alta voce',at:'Alle {t}: {w}'}],
pt:['Português','pt-PT',['É de manhã','É de tarde','É de noite','É madrugada'],['Manhã','Tarde','Noite'],{book:"Recordações",msgs:"Mensagens da família",ask:"Fazer uma pergunta",listen:"Estou a ouvir…",meds:"Está na hora dos medicamentos",call:'Ligar para {n}',calm:'Preciso de calma',music:'Música de antigamente',big:'Letra maior',small:'Letra normal',day:'O meu dia',who:'Quem é quem',now:'agora',safe:'{n}, está em segurança. {c} sabe onde está e vem ter consigo.',breathe:'Respire com o círculo. Inspire quando cresce, expire quando diminui.',ok:'Já estou melhor',read:'Ler em voz alta',at:'Às {t}: {w}'}],
pl:['Polski','pl-PL',['Jest rano','Jest popołudnie','Jest wieczór','Jest noc'],['Rano','Popołudnie','Wieczór'],{book:"Wspomnienia",msgs:"Wiadomości od rodziny",ask:"Zadaj pytanie",listen:"Słucham…",meds:"Pora na leki",call:'Zadzwoń: {n}',calm:'Potrzebuję spokoju',music:'Muzyka z dawnych lat',big:'Większy tekst',small:'Normalny tekst',day:'Mój dzień',who:'Kto jest kim',now:'teraz',safe:'{n}, jesteś w bezpiecznym miejscu. {c} wie, gdzie jesteś, i zaraz przyjdzie.',breathe:'Oddychaj razem z kołem. Wdech, gdy rośnie, wydech, gdy maleje.',ok:'Już lepiej',read:'Przeczytaj na głos',at:'O {t}: {w}'}],
ro:['Română','ro-RO',['Este dimineață','Este după-amiază','Este seară','Este noapte'],['Dimineață','După-amiază','Seară'],{book:"Amintiri",msgs:"Mesaje de la familie",ask:"Pune o întrebare",listen:"Ascult…",meds:"Este ora medicamentelor",call:'Sună: {n}',calm:'Am nevoie de liniște',music:'Muzică de altădată',big:'Text mai mare',small:'Text normal',day:'Ziua mea',who:'Cine este cine',now:'acum',safe:'{n}, ești în siguranță. {c} știe unde ești și vine la tine.',breathe:'Respiră odată cu cercul. Inspiră când crește, expiră când se micșorează.',ok:'Mi-e mai bine',read:'Citește cu voce tare',at:'La ora {t}: {w}'}],
el:['Ελληνικά','el-GR',['Είναι πρωί','Είναι απόγευμα','Είναι βράδυ','Είναι νύχτα'],['Πρωί','Απόγευμα','Βράδυ'],{book:"Αναμνήσεις",msgs:"Μηνύματα από την οικογένεια",ask:"Κάνε μια ερώτηση",listen:"Σε ακούω…",meds:"Ώρα για τα φάρμακα",call:'Κλήση: {n}',calm:'Χρειάζομαι ηρεμία',music:'Μουσική από τα παλιά',big:'Μεγαλύτερα γράμματα',small:'Κανονικά γράμματα',day:'Η μέρα μου',who:'Ποιος είναι ποιος',now:'τώρα',safe:'{n}, είσαι ασφαλής. {c} ξέρει πού είσαι και έρχεται.',breathe:'Ανάπνεε μαζί με τον κύκλο. Εισπνοή όταν μεγαλώνει, εκπνοή όταν μικραίνει.',ok:'Είμαι καλύτερα',read:'Ανάγνωση',at:'Στις {t}: {w}'}],
tr:['Türkçe','tr-TR',['Şimdi sabah','Şimdi öğleden sonra','Şimdi akşam','Şimdi gece'],['Sabah','Öğleden sonra','Akşam'],{book:"Anılar",msgs:"Aileden mesajlar",ask:"Bir soru sor",listen:"Dinliyorum…",meds:"İlaç zamanı",call:'{n} ara',calm:'Huzursuz hissediyorum',music:'Eski günlerin müziği',big:'Daha büyük yazı',small:'Normal yazı',day:'Günüm',who:'Kim kimdir',now:'şimdi',safe:'{n}, güvendesin. {c} nerede olduğunu biliyor ve sana geliyor.',breathe:'Daireyle birlikte nefes al. Büyürken nefes al, küçülürken nefes ver.',ok:'Şimdi daha iyiyim',read:'Sesli oku',at:'Saat {t}: {w}'}],
ar:['العربية','ar-SA',['الوقت الآن صباح','الوقت الآن بعد الظهر','الوقت الآن مساء','الوقت الآن ليل'],['صباح','بعد الظهر','مساء'],{book:"ذكريات",msgs:"رسائل من العائلة",ask:"اطرح سؤالاً",listen:"أنا أستمع…",meds:"حان وقت الدواء",call:'اتصل بـ {n}',calm:'أحتاج إلى الهدوء',music:'موسيقى الزمن الجميل',big:'خط أكبر',small:'خط عادي',day:'يومي',who:'من هو من',now:'الآن',safe:'{n}، أنت في أمان. {c} يعرف أين أنت وهو قادم إليك.',breathe:'تنفّس مع الدائرة. شهيق عندما تكبر، وزفير عندما تصغر.',ok:'أنا أفضل الآن',read:'اقرأ بصوت عالٍ',at:'الساعة {t}: {w}'}],
ru:['Русский','ru-RU',['Сейчас утро','Сейчас день','Сейчас вечер','Сейчас ночь'],['Утро','День','Вечер'],{book:"Воспоминания",msgs:"Сообщения от семьи",ask:"Задать вопрос",listen:"Я слушаю…",meds:"Пора принять лекарства",call:'Позвонить: {n}',calm:'Мне нужно успокоиться',music:'Музыка прежних лет',big:'Крупный шрифт',small:'Обычный шрифт',day:'Мой день',who:'Кто есть кто',now:'сейчас',safe:'{n}, вы в безопасности. {c} знает, где вы, и скоро придёт.',breathe:'Дышите вместе с кругом. Вдох, когда он растёт, выдох, когда уменьшается.',ok:'Мне уже лучше',read:'Прочитать вслух',at:'В {t}: {w}'}],
uk:['Українська','uk-UA',['Зараз ранок','Зараз день','Зараз вечір','Зараз ніч'],['Ранок','День','Вечір'],{book:"Спогади",msgs:"Повідомлення від родини",ask:"Поставити запитання",listen:"Я слухаю…",meds:"Час прийняти ліки",call:'Зателефонувати: {n}',calm:'Мені потрібно заспокоїтися',music:'Музика давніх років',big:'Більший шрифт',small:'Звичайний шрифт',day:'Мій день',who:'Хто є хто',now:'зараз',safe:'{n}, ви в безпеці. {c} знає, де ви, і скоро прийде.',breathe:'Дихайте разом із колом. Вдих, коли воно росте, видих, коли зменшується.',ok:'Мені вже краще',read:'Прочитати вголос',at:'О {t}: {w}'}],
zh:['中文','zh-CN',['现在是早上','现在是下午','现在是晚上','现在是夜里'],['早上','下午','晚上'],{book:"回忆",msgs:"家人的留言",ask:"问个问题",listen:"我在听…",meds:"该吃药了",call:'打电话给{n}',calm:'我需要平静',music:'老歌',big:'大字',small:'正常字体',day:'我的一天',who:'谁是谁',now:'现在',safe:'{n}，你很安全。{c}知道你在哪里，正在赶来。',breathe:'跟着圆圈呼吸。圆圈变大时吸气，变小时呼气。',ok:'我好多了',read:'朗读',at:'{t}：{w}'}],
hi:['हिन्दी','hi-IN',['अभी सुबह है','अभी दोपहर है','अभी शाम है','अभी रात है'],['सुबह','दोपहर','शाम'],{book:"यादें",msgs:"परिवार के संदेश",ask:"सवाल पूछें",listen:"मैं सुन रहा हूँ…",meds:"दवा का समय हो गया है",call:'{n} को फ़ोन करें',calm:'मुझे शांति चाहिए',music:'पुराने गाने',big:'बड़े अक्षर',small:'सामान्य अक्षर',day:'मेरा दिन',who:'कौन कौन है',now:'अभी',safe:'{n}, आप सुरक्षित हैं। {c} जानते हैं कि आप कहाँ हैं और आपके पास आ रहे हैं।',breathe:'घेरे के साथ साँस लें। बड़ा हो तो साँस अंदर, छोटा हो तो साँस बाहर।',ok:'अब मैं ठीक हूँ',read:'पढ़कर सुनाएँ',at:'{t} बजे: {w}'}]};
const P=()=>PL[S.plang]||PL.nl;
const tx=(k,o={})=>P()[4][k].replace('{n}',o.n??S.carer).replace('{c}',o.c??S.carer).replace('{t}',o.t??'').replace('{w}',o.w??'');
const partIdx=h=>h>=6&&h<12?0:h>=12&&h<18?1:h>=18&&h<23?2:3;
const nextItem=()=>{const d=new Date(),now=d.getHours()*60+d.getMinutes();return S.program.find(it=>{const[a,b]=it.t.split(':').map(Number);return a*60+b>now})};
const drawClock=()=>{const d=new Date(),h=d.getHours()+d.getMinutes()/60;const pi=partIdx(d.getHours());const L=P();
$('part').textContent=L[2][pi];
$('date').textContent=d.toLocaleDateString(L[1],{weekday:'long',day:'numeric',month:'long',year:'numeric'});
$('time').textContent=d.toLocaleTimeString(L[1],{hour:'2-digit',minute:'2-digit'});
const night=pi===3;const f=Math.min(1,Math.max(0,(h-6)/17));const ang=Math.PI*(1-f);const x=200+160*Math.cos(ang),y=150-130*Math.sin(ang);
const lab=L[3].map((t,i)=>`<text x="${[60,200,340][i]}" y="166" text-anchor="middle" font-size="15" fill="#fff" opacity="${i===pi?1:.6}" font-weight="${i===pi?700:400}">${esc(t)}</text>`).join('');
$('arc').innerHTML=`<path d="M40 150 A160 130 0 0 1 360 150" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 12"/><line x1="20" y1="150" x2="380" y2="150" stroke="rgba(255,255,255,.5)" stroke-width="2"/>`+
(night?`<g transform="translate(200 70)"><circle r="30" fill="#e9eefb"/><circle cx="12" cy="-8" r="26" fill="var(--band)"/></g>`:`<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)})"><circle r="34" fill="#f2c230" opacity=".25"/><circle r="24" fill="#f2c230"/><circle cx="-7" cy="-7" r="8" fill="#fff" opacity=".45"/></g>`)+lab;
const items=[...S.program,...(S.appts||[]).filter(a=>a.d===today()).map(a=>({t:a.t||'',w:a.w+(a.where?' ('+a.where+')':''),ap:1}))].sort((a,b)=>a.t.localeCompare(b.t));
const now=d.getHours()*60+d.getMinutes();let cur=-1;items.forEach((it,i)=>{const[hh,mm]=it.t.split(':').map(Number);if(hh*60+mm<=now)cur=i});
$('prog').innerHTML=items.map((it,i)=>`<li class="${i===cur?'now':''}"><b>${esc(it.t)}</b><span>${it.ap?'<b>◆</b> ':''}${esc(it.w)}${i===cur?` <span class="mut">(${esc(tx('now'))})</span>`:''}</span></li>`).join('')||'<li class="mut">Nog geen dagprogramma. Voeg het toe bij Familie.</li>'};
const renderToday=()=>{S.program.sort((a,b)=>a.t.localeCompare(b.t));const rtl=S.plang==='ar';
['v-vandaag','calm'].forEach(id=>{$(id).dir=rtl?'rtl':'ltr';$(id).lang=P()[1]});
drawClock();$('setupBanner').hidden=!!S.setup;
const tel=S.phone.replace(/[^\d+]/g,'');$('callBtn').textContent=tx('call');$('callBtn').href='tel:'+tel;$('callTxt').textContent=S.carer+': '+S.phone;
$('calmBtn').textContent=tx('calm');$('bookBtn').textContent=tx('book');if(!listening)$('askBtn').textContent=tx('ask');$('musBtn').textContent=tx('music');$('readBtn').textContent=tx('read');$('hDay').textContent=tx('day');$('hWho').textContent=tx('who');
$('calmHelp').textContent=tx('breathe');$('calmClose').textContent=tx('ok');
$('people').innerHTML=S.people.map(p=>`<div><b>${esc(p.n)}</b><span>${esc(p.r)}</span></div>`).join('');document.body.classList.toggle('big',!!S.big);$('bigBtn').textContent=S.big?tx('small'):tx('big');
};
setInterval(()=>{drawClock();if(typeof renderDue==='function')renderDue()},30000);
const speak=t=>{try{if(!('speechSynthesis' in window)){toast('Voorlezen werkt niet in deze browser');return}speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang=P()[1];u.rate=.85;const base=P()[1].slice(0,2);const v=speechSynthesis.getVoices().find(v=>v.lang&&v.lang.toLowerCase().startsWith(base));if(v)u.voice=v;speechSynthesis.speak(u)}catch(e){toast('Voorlezen werkt niet in deze browser')}};
$('readBtn').onclick=()=>{const d=new Date();const L=P();const n=nextItem();speak(L[2][partIdx(d.getHours())]+'. '+d.toLocaleDateString(L[1],{weekday:'long',day:'numeric',month:'long'})+'. '+d.toLocaleTimeString(L[1],{hour:'2-digit',minute:'2-digit'})+'.'+(n?' '+tx('at',{t:n.t,w:n.w}):''))};
$('calmBtn').onclick=()=>{const t=tx('safe',{n:S.name});$('calmTxt').textContent=t;$('calm').classList.add('on');$('calmClose').focus();speak(t+' '+tx('breathe'))};
$('calmClose').onclick=()=>{$('calm').classList.remove('on');try{speechSynthesis.cancel()}catch(e){}};
$('bigBtn').onclick=()=>{S.big=!S.big;save();renderToday()};

/* ---------- dagboek ---------- */
const SC=['Heel suf','Suf','Wisselend','Redelijk','Helder'];
const flagsAll=()=>[...T[S.type].f,...CF];
const flagName=k=>{for(const t of Object.values(T))for(const [a,b] of t.f)if(a===k)return b;const c=CF.find(x=>x[0]===k);return c?c[1]:k};
$('scale').innerHTML=SC.map((t,i)=>`<label><input type="radio" name="a" value="${i+1}" ${i===2?'checked':''}>${i+1}<br>${t}</label>`).join('');
const fmt=d=>new Date(d+'T12:00').toLocaleDateString('nl-NL',{weekday:'short',day:'numeric',month:'short'});
const renderLog=()=>{$('logIntro').textContent=S.type==='lbd'||S.type==='pdd'?'Bij deze vorm wisselen goede en slechte dagen sterk. Een paar tikjes per dag laten de arts patronen zien die je anders vergeet.':'Een paar tikjes per dag laten de arts zien hoe het écht gaat, ook tussen de afspraken door.';
$('flags').innerHTML=flagsAll().map(([k,t])=>`<label><input type="checkbox" value="${k}">${t}</label>`).join('');
S.log.sort((a,b)=>b.d.localeCompare(a.d));const m=Object.fromEntries(S.log.map(e=>[e.d,e]));const key=T[S.type].f[0][0];
$('bars').innerHTML=Array.from({length:14},(_,i)=>dayOff(i)).map(d=>{const e=m[d];return `<div class="bar"><span>${fmt(d)}</span>${e?`<i style="width:${e.a*20}%" title="${SC[e.a-1]}"></i>`:'<span class="mut">niet ingevuld</span>'}<em>${e&&e.f.includes(key)?'●':''}</em></div>`}).join('')+`<p class="mut">Balk = hoe helder (langer is helderder). Rode stip = ${esc(T[S.type].f[0][1].toLowerCase())}.</p>`;
$('entries').innerHTML=S.log.slice(0,20).map(e=>`<div class="entry"><b>${fmt(e.d)}</b>: ${SC[e.a-1]}${e.f.length?' · '+e.f.map(k=>esc(flagName(k))).join(', '):''}${e.n?'<br>'+esc(e.n):''}</div>`).join('');
$('sampleNote').textContent=S.log.some(e=>e.s)?'De ingevulde dagen zijn voorbeeldgegevens. Wis ze met "Wis alles" en begin met je eigen dagboek.':''};
$('logForm').onsubmit=ev=>{ev.preventDefault();const a=+document.querySelector('[name=a]:checked').value;const f=[...document.querySelectorAll('#flags input:checked')].map(i=>i.value);
S.log=S.log.filter(e=>e.d!==today());S.log.push({d:today(),a,f,n:$('note').value.trim(),by:S.me||''});save();renderLog();toast('Opgeslagen voor vandaag');$('note').value=''};
$('copyLog').onclick=()=>{const L=S.log.slice(0,30);const cnt={};L.forEach(e=>e.f.forEach(k=>cnt[k]=(cnt[k]||0)+1));
copyText(`Dagboek ${S.name} (${T[S.type].n}), laatste ${L.length} ingevulde dagen\nGemiddelde helderheid: ${(L.reduce((s,e)=>s+e.a,0)/(L.length||1)).toFixed(1)} van 5\n`+Object.entries(cnt).map(([k,n])=>`${flagName(k)}: ${n}x`).join('\n')+'\n\n'+L.map(e=>`${e.d}: ${SC[e.a-1]}${e.f.length?' | '+e.f.map(flagName).join(', '):''}${e.n?' | '+e.n:''}`).join('\n'),'Overzicht gekopieerd. Plak het in een mail of bericht aan de arts.')};
const twice=(btn,label,fn)=>{if(btn.dataset.sure){fn();delete btn.dataset.sure;btn.textContent=label}else{btn.dataset.sure=1;btn.textContent='Zeker weten? Tik nog eens'}};
$('clearLog').onclick=()=>twice($('clearLog'),'Wis alles',()=>{S.log=[];save();renderLog();toast('Dagboek gewist')});

/* ---------- wat nu ---------- */
const renderSit=()=>{const t=T[S.type];const em=C[S.ctry][1];const X=SITX[S.flang];
$('sitIntro').textContent=X?X.intro:`Afgestemd op ${t.n.toLowerCase()}. Kies wat er nu gebeurt: korte stappen voor als je even niet helder kunt denken.`;
const ids=[...t.s,...COMMON_S.filter(x=>!t.s.includes(x))];
$('sits').innerHTML=ids.map(id=>{const[ti,st]=(X&&X[id])||SIT[id];const spec=t.s.includes(id)&&!COMMON_S.includes(id);return `<details><summary>${ti}${spec?`<span class="tag">${X?X.tag:'bij deze vorm'}</span>`:''}</summary><ol>${st.map(x=>`<li>${x.replace('het noodnummer','het noodnummer ('+em+')').replace("le numéro d'urgence","le numéro d'urgence ("+em+')').replace('the emergency number','the emergency number ('+em+')')}</li>`).join('')}</ol></details>`}).join('');
$('emerg').innerHTML=X?`<b>${X.em}</b> <b class="tel">${esc(em)}</b>.`:`<b>Spoed:</b> buiten bewustzijn, benauwd, ernstige val met hoofdletsel, of plotseling niet meer kunnen praten of bewegen: bel <b class="tel">${esc(em)}</b>${S.ctry==='xx'?' (of het noodnummer van jouw land)':''}.`};

/* ---------- familie ---------- */
const renderFam=()=>{if(S.medDate!==today()){S.medDone={};S.medDate=today()}
$('tasks').innerHTML=S.tasks.map((t,i)=>`<li class="${t.done?'done':''}"><input type="checkbox" data-t="${i}" ${t.done?'checked':''} aria-label="Klaar"><span>${esc(t.w)} <span class="mut">· ${esc(t.who)}</span></span><button class="x" data-dt="${i}" aria-label="Verwijder">×</button></li>`).join('');
$('progEdit').innerHTML=S.program.map((p,i)=>`<li><span><b>${esc(p.t)}</b> ${esc(p.w)}</span><button class="x" data-dp="${i}" aria-label="Verwijder">×</button></li>`).join('');
$('asks').innerHTML=ASKS.map((a,i)=>`<div class="msg"><span>${esc(a.replaceAll('{n}',S.name))}</span><button class="small ghost" data-ask="${i}">Kopieer</button><a class="btn small" href="https://wa.me/?text=${encodeURIComponent(a.replaceAll('{n}',S.name))}">WhatsApp</a></div>`).join('');
$('offers').innerHTML=OFFERS.map(([t,d])=>`<div class="tile"><b>${t}</b><br><span class="mut">${d}</span></div>`).join('')};
document.addEventListener('change',e=>{const d=e.target.dataset;if(d.m!=null){S.medDone[d.m]=e.target.checked;save();renderFam()}if(d.t!=null){S.tasks[d.t].done=e.target.checked;save();renderFam()}if(e.target.closest('#safe')){S.safe[e.target.value]=e.target.checked;save()}});
document.addEventListener('click',e=>{const d=e.target.dataset;if(d.dm!=null){S.meds.splice(d.dm,1);S.medDone={};save();renderFam()}else if(d.dt!=null){S.tasks.splice(d.dt,1);save();renderFam()}else if(d.dp!=null){S.program.splice(d.dp,1);save();renderFam();renderToday()}else if(d.ask!=null){copyText(ASKS[d.ask].replaceAll('{n}',S.name),'Bericht gekopieerd')}});
$('taskForm').onsubmit=e=>{e.preventDefault();const w=$('taskW').value.trim();if(!w)return;S.tasks.push({w,who:$('taskWho').value.trim()||'?',done:false});$('taskW').value='';$('taskWho').value='';save();renderFam()};
$('progForm').onsubmit=e=>{e.preventDefault();const w=$('progW').value.trim();if(!w)return;S.program.push({t:$('progT').value||'10:00',w});$('progW').value='';save();renderFam();renderToday()};

/* ---------- meer ---------- */
const renderMore=()=>{const t=T[S.type];const c=C[S.ctry];
$('typeSum').textContent='Over '+t.n.toLowerCase();
$('typeInfo').innerHTML=`<p>${t.d}</p><h3>Kenmerken</h3><ul>${t.k.map(x=>`<li>${x}</li>`).join('')}</ul><h3>Wat helpt</h3><ul>${t.tips.map(x=>`<li>${x}</li>`).join('')}</ul><p class="mut">Andere vorm? Wijzig het bij <a href="#instellen">Instellen</a>.</p>`;
$('ctryTag').textContent=c[0];
$('lines').innerHTML=`<ul class="lines">${c[2].map(([l,n])=>`<li><span>${esc(l)}</span><a class="tel" href="tel:${n.replace(/\s/g,'')}">${esc(n)}</a></li>`).join('')}<li><span>Noodnummer</span><a class="tel" href="tel:${c[1]}">${c[1]}</a></li></ul>`+
(S.ctry==='ma'?'<p class="mut">Er is ook de Association Maroc Alzheimer in Rabat, met afdelingen in Fès en Marrakech en een dagcentrum.</p>':'')+
(!c[2].length?'<div class="card us"><b>Geen aparte hulplijn gevonden voor dit land? Dan zijn wij de hulp.</b> Gebruik <a href="#watnu">Wat nu?</a> voor directe stappen en de <a href="#gids">Gids</a> voor uitleg, dag en nacht. Bel bij gevaar altijd het noodnummer.</div>':'')+'<p class="mut">Lokale Alzheimervereniging zoeken: <a href="https://www.alzint.org/">Alzheimer\'s Disease International</a> (wereldwijd) of <a href="https://www.alzheimer-europe.org/">Alzheimer Europe</a>.</p>'+
'<p class="mut">Nummers gecontroleerd in november 2026. Controleer openingstijden op de website van de organisatie.</p>';
renderCard();
$('home').innerHTML=(S.home==='huis'?'<p><b>Je naaste woont in een zorghuis.</b> Hieronder staan tips voor goed bezoek en samenwerken met het personeel.</p>':'')+HOME.map(([h,l])=>`<h3>${h}</h3><ul>${l.map(x=>`<li>${x}</li>`).join('')}</ul>`).join('');
$('profile').innerHTML=PF.map(([id,l])=>`<label for="${id}">${l}</label><textarea id="${id}" style="min-height:60px">${esc(S.prof[id]||'')}</textarea>`).join('');
$('safe').innerHTML=SAFE.map((x,i)=>`<li><input type="checkbox" value="${i}" ${S.safe[i]?'checked':''} aria-label="Gedaan"><span>${x}</span></li>`).join('');
$('tools').innerHTML=TOOLS.map(([a,b])=>`<p><b>${a}</b><br>${b}</p>`).join('')+'<p class="mut">Veel hulpmiddelen worden (deels) vergoed via de gemeente, het ziekenfonds of de zorgverzekering. Vraag het aan je zorgcoördinator.</p>';
$('qs').innerHTML=['Welke vorm van dementie is het precies, en hoe zeker is dat?','Welke medicijnen kunnen helpen, en welke moeten we vermijden?','Wat doen we bij een plotselinge verslechtering, en wie bellen we buiten kantoortijd?','Kunt u een zorgcoördinator of casemanager inschakelen?','Is er hulp bij bewegen, vallen, slikken en de nachtrust?','Mag hij of zij nog autorijden?','Wanneer is het goed om over wensen voor de laatste levensfase te praten?'].map(q=>`<li>${q}</li>`).join('');
$('pro').innerHTML='<p>Een idee voor de toekomst: de basis blijft gratis, voor wie intensief zorgt komt er meer.</p><div class="plans">'+PRO.map(([h,l,p])=>`<div class="plan ${p?'pro':''}"><h4>${h}</h4>${p?'<span class="tag" style="margin:6px 0 0">in ontwikkeling</span>':''}<ul>${l.map(x=>`<li>${x}</li>`).join('')}</ul></div>`).join('')+'</div><p class="mut">AI-advies blijft een hulpmiddel: bij twijfel, spoed of medicijnen beslist altijd een arts.</p>'};
const cardText=()=>`MEDISCHE ALARMKAART\n${S.name} heeft ${T[S.type].n.toUpperCase()}.\n${T[S.type].card}\n\nAdres: ${S.card.adres||'-'}\nBel: ${S.carer} ${S.phone}\nArts: ${S.card.arts||'-'}\nMedicijnen / overig: ${S.card.meds||S.meds.map(m=>m.n).join(', ')||'-'}`;
const renderQR=()=>{const el=$('qr');if(!el)return;el.innerHTML='';try{if(typeof QRCode==='undefined'){el.textContent='QR-code laadt niet';return}new QRCode(el,{text:cardText(),width:170,height:170,correctLevel:QRCode.CorrectLevel.L});el.querySelectorAll('img').forEach(i=>i.alt='')}catch(e){el.textContent='Te veel tekst voor een QR-code; maak de medicijnlijst korter.'}};
const renderCard=()=>{if(location.hash==='#meer')setTimeout(renderQR,0);$('cAdres').value=S.card.adres;$('cArts').value=S.card.arts;$('cMeds').value=S.card.meds;
$('idcard').innerHTML=`<h4>Medische alarmkaart</h4><p><b>${esc(S.name)}</b> heeft <b>${esc(T[S.type].n.toLowerCase())}</b>.</p><p><b>Let op:</b> ${esc(T[S.type].card)}</p><p>Bel: ${esc(S.carer)} · ${esc(S.phone)}<br>Arts: ${esc(S.card.arts||'—')}<br>Adres: ${esc(S.card.adres||'—')}<br>Medicijnen: ${esc(S.card.meds||S.meds.map(m=>m.n).join(', ')||'—')}</p>`};
$('saveCard').onclick=()=>{S.card={adres:$('cAdres').value.trim(),arts:$('cArts').value.trim(),meds:$('cMeds').value.trim()};save();renderCard();toast('Kaart bijgewerkt')};
$('copyCard').onclick=()=>copyText(cardText(),'Kaarttekst gekopieerd');
const readProf=()=>{PF.forEach(([id])=>S.prof[id]=$(id).value.trim())};
$('saveProf').onclick=()=>{readProf();save();toast('"Dit ben ik" opgeslagen')};
$('copyProf').onclick=()=>{readProf();save();copyText(`DIT BEN IK: ${S.name}\n(${T[S.type].n})\n\n`+PF.map(([id,l])=>`${l}\n${S.prof[id]||'-'}`).join('\n\n')+`\n\nContact familie: ${S.carer} ${S.phone}`,'Gekopieerd voor het personeel')};
$('reset').onclick=()=>twice($('reset'),'Alle gegevens wissen',()=>{try{localStorage.removeItem(K)}catch(e){}S=JSON.parse(JSON.stringify(def));S.log=[];save();renderAll();toast('Alles gewist')});

/* ---------- muziek ---------- */
$('mReg').innerHTML=Object.entries(MUS).map(([k,v])=>`<option value="${k}">${v[0]}</option>`).join('');
const renderMusic=()=>{const by=parseInt(S.birth,10);const ok=by>1900&&by<2010;
let decs=ok?[...new Set([by+10,by+20,by+30].map(y=>Math.floor(y/10)*10))]:[1950,1960,1970];
decs=decs.map(d=>Math.min(1990,Math.max(1950,d)));decs=[...new Set(decs)];
$('musIntro').textContent=ok?`${S.name} is geboren in ${by}. De muziek uit de jaren ${decs.map(d=>String(d).slice(2)).join(', ')} roept vaak de sterkste herinneringen op.`:'Vul bij Instellen het geboortejaar in voor muziek uit de juiste jaren.';
$('mReg').value=S.mreg;const R=MUS[S.mreg]||MUS.int;
$('music').innerHTML=decs.map(d=>`<h3>Jaren ${String(d).slice(2)}</h3><div class="grid">${R[1][d].map(a=>{const q=encodeURIComponent(a);return `<div class="tile artist"><b>${esc(a)}</b><div class="row"><a class="btn small" href="https://www.youtube.com/results?search_query=${q}">YouTube</a><a class="btn small ghost" href="https://open.spotify.com/search/${q}">Spotify</a></div></div>`}).join('')}</div>`).join('')};
$('mReg').onchange=()=>{S.mreg=$('mReg').value;save();renderMusic()};

/* ---------- instellen ---------- */
$('sType').innerHTML=Object.entries(T).map(([k,v])=>`<option value="${k}">${v.n}</option>`).join('');
$('sCtry').innerHTML=CO.map(k=>`<option value="${k}">${C[k][0]}</option>`).join('');
$('sLang').innerHTML=Object.entries(PL).map(([k,v])=>`<option value="${k}">${v[0]}</option>`).join('');
const fillSettings=()=>{$('sFLang').innerHTML=Object.entries(FL).map(([k,v])=>`<option value="${k}">${v[0]}</option>`).join('');$('sFLang').value=S.flang;$('sLang').value=S.plang;$('sType').value=S.type;$('sCtry').value=S.ctry;$('sHome').value=S.home;$('fName').value=S.name;$('fBirth').value=S.birth;$('fCarer').value=S.carer;$('fPhone').value=S.phone;$('fPeople').value=S.people.map(p=>p.n+', '+p.r).join('\n')};
const MR={nl:'nl',be:'nl',sr:'nl',cw:'nl',aw:'nl',de:'de',at:'de',ch:'de',fr:'fr',lu:'fr',sn:'fr',ma:'ar',dz:'ar',tn:'ar',eg:'ar',sa:'ar',ae:'ar',qa:'ar',kw:'ar',jo:'ar',lb:'ar',tr:'tr'};
$('saveInfo').onclick=()=>{const nc=$('sCtry').value;if(nc!==S.ctry)S.mreg=MR[nc]||'int';
S.type=$('sType').value;S.plang=$('sLang').value;S.flang=$('sFLang').value;S.ctry=nc;S.home=$('sHome').value;S.name=$('fName').value.trim()||'Papa';S.birth=$('fBirth').value.trim();S.carer=$('fCarer').value.trim()||'familie';S.phone=$('fPhone').value.trim();
S.people=$('fPeople').value.split('\n').map(l=>l.split(',')).filter(a=>a[0].trim()).map(a=>({n:a[0].trim(),r:(a.slice(1).join(',')||'').trim()}));S.setup=true;
const stored=save();
renderAll();
if (!stored) { $('storageFailure').scrollIntoView(); return; }
toast(setupText().saved);
location.hash='#vandaag'};

/* ---------- gids ---------- */
const GUIDE=[
['zien','Hoe de hersenen zien',"Bij dementie kunnen de ogen gezond zijn, terwijl de hersenen beelden verkeerd uitleggen. Een jas aan de deur wordt een man, een zwarte mat een gat, een patroon op de muur een gezicht of beestjes. Dat heet een misvatting. Bij Lewy body dementie komen daarnaast echte hallucinaties veel voor. Ouderen hebben bovendien veel meer contrast nodig om dingen te zien.",
["Denk bij vreemd gedrag eerst: wat ziet hij of zij hier?","Ga op zijn of haar hoogte zitten en kijk mee, bij hetzelfde licht","Zorg voor goed, gelijkmatig licht, vooral 's avonds","Laat ogen en bril regelmatig controleren"],
["Zeggen dat iemand 'het zich verbeeldt'","Lachen om wat iemand ziet","Wachten tot het donker is om de lampen aan te doen"],
"Ongeveer 70% van de mensen met Lewy body dementie krijgt ooit visuele hallucinaties, vaker 's avonds door schemer en schaduwen (Lewy Body Society). Ouderen hebben ongeveer drie keer zoveel contrast nodig als jongeren om voorwerpen te vinden (Victoria State Government)."],
['muren','Muren, vloeren en licht',"Wat voor ons gezellig of mooi is, kan voor iemand met dementie verwarrend of eng zijn. Rustig, effen en goed verlicht is het veiligst.",
["Effen, lichte en matte muren","Effen, matte vloer zonder glans","Gelijkmatig licht in de hele kamer, meerdere lampen","Gordijnen dicht als het schemert (geen spiegelende ramen)","Contrast waar het telt: deur, stoel, bed, toiletbril, trapleuning","Gekleurde tape op glazen deuren en de rand van traptreden","Jassen en kamerjassen in een kast"],
["Reliëfbehang, structuurpleister en drukke patronen: die kunnen gaan 'bewegen' of op gezichten, dieren of insecten lijken","Zwarte of heel donkere matten en tegels: die lijken een gat waar je in kunt vallen","Glimmende vloeren: die lijken nat of glad","Spiegels en donkere ramen die verwarren: iemand denkt dat er een vreemde in huis is","Felle spotjes met harde schaduwen","Drempels, losse kleden en kleurovergangen op de vloer: die lijken een trede","Vaak meubels verplaatsen"],
"Heel donkere kleuren worden bij dementie en slecht zien vaak ervaren als een gat en niet als een voorwerp (dementie.nl, Oogwenken). Dementia UK raadt aan drukke patronen op tapijt of tegels te vermijden, reflecties in ramen te voorkomen en jassen niet aan deuren te hangen. De NHS raadt matten af, omdat mensen denken dat ze eroverheen moeten stappen. Bij Lewy body dementie bleek in een Japanse casestudy dat het aanpassen van de omgeving, na foto's van het huis, hallucinaties kan verminderen."],
['eten','Eten en drinken',"Veel mensen met dementie eten en drinken te weinig. Een belangrijke reden is dat ze het eten slecht zien: wit eten op een wit bord op een wit tafelkleed.",
["Effen gekleurde borden en bekers die afsteken tegen het eten (bijv. rood of blauw)","Een effen placemat die afsteekt tegen tafel en bord","Kleine porties, één gerecht tegelijk","Vertrouwde gerechten van vroeger","Samen eten; zelf ook eten, dan doet de ander het na","Drinken altijd in zicht en binnen handbereik"],
["Wit op wit, of een tafelkleed met een druk patroon","Een vol bord met alles tegelijk","Haasten of steeds vragen 'eet nou eens'","Bestek of borden die op elkaar lijken"],
"In een studie van Boston University aten mensen met gevorderde Alzheimer ongeveer 25% meer en dronken ze 84% meer met felrode borden en bekers dan met witte (Dunne e.a., Clinical Nutrition 2004). Het was een kleine studie met negen mannen, maar het is een goedkope en veilige aanpassing."],
['praten','Praten en omgaan',"Voor iemand met dementie is zijn of haar beleving echt. Corrigeren voelt als falen en maakt onzeker. Meegaan in de beleving geeft rust.",
["Kom van voren, maak oogcontact en noem je naam","Korte zinnen, één vraag tegelijk","Keuze uit twee: 'Thee of koffie?' in plaats van 'Wat wil je drinken?'","Wacht rustig op het antwoord","Benoem het gevoel: 'Je bent ongerust, hè?'","Praat mét hem of haar, niet over hem of haar","Gebruik aanraking als die prettig is, zoals een hand op de arm"],
["Corrigeren of in discussie gaan ('Nee, dat klopt niet')","Overhoren: 'Weet je nog?', 'Wie ben ik?'","Steeds opnieuw vertellen dat een partner of ouder overleden is: dat is elke keer opnieuw rouwen","Kinderlijk praten","Van achteren aanraken of verrassen","Praten terwijl de tv aanstaat"],
"Corrigeren maakt iemand onzeker en kan ertoe leiden dat hij of zij zich terugtrekt (Alzheimer Nederland, MAX). UZ Leuven adviseert mee te gaan in het verhaal, gevoelens te erkennen en zo weinig mogelijk te corrigeren."],
['gedrag','Onrust en moeilijk gedrag',"Gedrag is een boodschap. Iemand die niet meer goed kan zeggen wat er mis is, laat het zien: met onrust, roepen, slaan of weigeren. De meest gemiste oorzaak is pijn.",
["Ga stap voor stap: 1. Pijn of lichaam (tanden, blaas, verstopping, wonden, honger, dorst) 2. Te veel of te weinig prikkels 3. Angst, verveling of eenzaamheid 4. Pas daarna praten over medicijnen","Schrijf op wanneer het gebeurt en wat eraan voorafging (dagboek)","Laat bij twijfel pijn behandelen en kijk of het gedrag verandert"],
["Meteen een kalmeringsmiddel vragen","Boos worden of terugduwen","Vastbinden of opsluiten zonder overleg met de arts","Denken dat het expres is"],
"Bij verpleeghuisbewoners met dementie heeft op elk moment 45 tot 80% pijn, en tot 80% vertoont moeilijk gedrag (STA OP!-studie, BMC Geriatrics 2011). De Nederlandse stapsgewijze methode STA OP! zoekt eerst naar lichamelijke oorzaken en verminderde in een gerandomiseerde studie de geobserveerde pijn."],
['medicijnen','Medicijnen: let op',"Sommige medicijnen helpen, andere maken verwardheid of vallen erger. Vooral kalmeringsmiddelen en antipsychotica hebben grote risico's bij dementie.",
["Vraag elk jaar een medicatiecontrole bij huisarts of apotheker","Vraag bij elk nieuw medicijn: kan dit verwardheid of vallen geven?","Draag de alarmkaart bij je (bij Lewy body en parkinsondementie extra belangrijk)","Probeer eerst alles zonder medicijnen: zie Onrust en moeilijk gedrag"],
["Zelf slaappillen, allergiepillen of plaspillen geven zonder overleg: sommige maken de verwardheid erger","Medicijnen stoppen zonder overleg","Accepteren dat een antipsychoticum 'gewoon' maandenlang doorloopt zonder evaluatie"],
"De Nederlandse richtlijn (2025) zegt: overweeg antipsychotica alleen bij ernstige symptomen en als niet-medicamenteuze aanpakken voldoende geprobeerd zijn. De bijsluiter van bijvoorbeeld quetiapine waarschuwt voor een hoger risico op beroerte en overlijden bij dementie. Bij Lewy body dementie reageert ongeveer de helft heftig op antipsychotica (Dementia UK)."],
['zintuigen','Horen en zien',"Slecht horen en slecht zien maken verwardheid, achterdocht en eenzaamheid erger. Het is een van de makkelijkste dingen om te verbeteren.",
["Hoorapparaat en bril dragen, schoon en met goede batterijen","Jaarlijks gehoor en ogen laten controleren","Schrijf namen en reservebatterijen in een vaste la"],
["Denken: 'Dat hoorapparaat heeft toch geen zin meer'","Bril of hoorapparaat 'opbergen' in het verpleeghuis waar niemand ze vindt"],
"In de grote ACHIEVE-studie (The Lancet, 2023) remden hoortoestellen de achteruitgang van het denken met ongeveer de helft, bij ouderen met gehoorverlies en een hoger risico, die nog géén dementie hadden. Ook bij dementie helpt goed horen bij contact. Slecht zicht kan zelf beelden geven (Charles Bonnet-syndroom); laat dan de oogarts kijken."],
['muziek','Muziek',"Muziek bereikt mensen vaak nog als woorden niet meer lukken. Vooral de muziek uit de jonge jaren.",
["Dagelijks een vaste muziekmoment","Eigen muziek van vroeger (zie Muziek van vroeger)","Samen zingen, neuriën, meebewegen","Kijk naar de reactie en pas aan"],
["Muziek de hele dag als achtergrond","Onbekende of harde muziek","Een koptelefoon opzetten en weglopen"],
"Een Cochrane-review (update 2023, 30 studies) concludeert dat muziektherapie waarschijnlijk depressieve klachten vermindert en mogelijk gedragsproblemen. Op geheugen is geen effect aangetoond, en het effect houdt na het stoppen niet aan: dus regelmatig blijven doen."],
['bezig','Bezig zijn en mensen ontmoeten',"Niets meer te doen hebben maakt somber en onrustig. Iets betekenen voor een ander geeft eigenwaarde.",
["Laat zoveel mogelijk zelf doen, ook als het langzamer gaat","Kies taken van vroeger: tafel dekken, vouwen, tuin, afwassen","Ga naar een ontmoetingscentrum, inloophuis of Alzheimer Café","Vrijwilligerswerk kan, ook met dementie"],
["Alles overnemen 'omdat het sneller gaat'","Kinderspelletjes die iemand vernederen","Lange dagen voor de tv"],
"In Nederland hadden Ontmoetingscentra, waar patiënt én mantelzorger samen steun krijgen, meer effect dan gewone dagbehandeling: minder gedragsproblemen en een groot effect op somberheid (Dröes e.a.). Vrijwilligerswerk via DemenTalent gaf minder angst, apathie en somberheid (Amsterdam UMC). Studies naar de Tovertafel laten minder apathie zien in verpleeghuizen."],
['slapen','Slapen en dag-nachtritme',"Onrustige nachten zijn een van de zwaarste dingen voor mantelzorgers. Een goed ritme overdag helpt de nacht.",
["Elke dag naar buiten, in het daglicht","Vaste tijden voor opstaan, eten en naar bed","Korte middagrust, niet urenlang","Nachtlampje op de route naar het toilet","Bij dromen uitbeelden: veilig bed, bespreek het met de arts"],
["Koffie, thee of cola na de middag","Overdag in een donkere kamer zitten","Zelf slaapmiddelen geven zonder overleg"],
"Dit zijn algemene adviezen uit richtlijnen en zorgpraktijk; het bewijs per maatregel is beperkt, maar ze zijn veilig en goedkoop."],
['veilig','Veiligheid en vrijheid',"Veiligheid is belangrijk, maar opsluiten of vastbinden maakt vaak banger en onrustiger.",
["GPS-hulpmiddel en ID in de jas","Buren en winkeliers inlichten","Gas, messen en medicijnen beveiligen","Bespreek risico's samen met de arts of zorgcoördinator"],
["Deuren op slot doen of iemand vastzetten zonder overleg","Iemand nog laten autorijden als dat niet meer veilig is"],
"Vrijheidsbeperking heeft vaak meer nadelen dan voordelen en is in veel landen wettelijk geregeld. Zoek eerst andere oplossingen samen met de zorgverleners."]];
const LOCAL={
be:[["Alzheimer Liga Vlaanderen","Gratis Dementielijn (0800 88 100), meer dan 100 regionale familiegroepen, vormingen voor mantelzorgers."],["Inloophuis Dementie","Gratis binnenlopen zonder afspraak, voor iedereen met vragen over dementie, met professionals, vrijwilligers en lotgenoten. Steeds meer gemeenten hebben er een."],["Praatcafé Dementie","Maandelijkse avonden met een thema en lotgenoten."],["Regionaal Expertisecentrum Dementie","Advies, vormingen en hulp in je regio, via dementie.be. Overzicht van de Vlaamse overheid op dementie.vlaanderen."],["Dienst maatschappelijk werk van je ziekenfonds","Helpt met premies, het zorgbudget, thuiszorg, dagverzorging en kortverblijf."],["Zorgrobot Tessa","Een 'bloempotje' dat met spraak herinnert aan medicijnen en afspraken. Het Wit-Gele Kruis in Antwerpen zet hem in."],["LEIF","Informatie over de voorafgaande wilsverklaring en het levenseinde (078 15 11 55). Regel het op tijd."],["Dagverzorging, kortverblijf, oppas","Opvang overdag of een paar dagen, zodat jij even kunt rusten. Vraag het via je ziekenfonds of OCMW."]],
nl:[["Casemanager dementie","Vaste begeleider na de diagnose; een verzekerd recht, via de huisarts. Er kunnen wachtlijsten zijn."],["Ontmoetingscentra en Odensehuizen","Er zijn er ruim 200 en bijna 60 in Nederland: ontmoeting, activiteiten en steun voor patiënt én mantelzorger."],["Alzheimer Café","Maandelijkse avonden met uitleg en lotgenoten, via Alzheimer Nederland."],["DementieLijn en Mantelzorglijn","0800 5088 en 030 760 60 55."],["Wmo-loket van de gemeente","Keukentafelgesprek voor huishoudelijke hulp, hulpmiddelen, woningaanpassing en respijtzorg zoals een logeerhuis."],["Wlz-indicatie (CIZ)","Nodig voor langdurige zorg, zoals een verpleeghuis."],["Zorgrobot Tessa","Wordt door sommige thuiszorgorganisaties ingezet; vraag naar vergoeding."],["dementie.nl en regelhulp.nl","Uitleg, tips en een persoonlijk overzicht van wat je kunt regelen."]]};
const SRC=[["Lewy Body Society: hallucinaties en visuele waarneming","https://www.dementiauk.org/wp-content/uploads/2022/09/Managing-hallucinations-visual-perceptual-changes-Lewy-Body-Society.pdf"],["Dementia UK: veranderingen in waarneming","https://dementiauk.org/wp-content/uploads/dementia-uk-changing-perceptions-leaflet.pdf"],["NHS: een dementievriendelijk huis","https://www.nhs.uk/conditions/dementia/living-with-dementia/home-environment"],["dementie.nl: Oogwenken (kleur en contrast)","https://www.dementie.nl/drupal/media/sites/default/files/media/2022-04/documents/pdf-Oogwenken_NL_1.7.pdf"],["Casestudy omgeving en hallucinaties bij Lewy body (2024)","https://pmc.ncbi.nlm.nih.gov/articles/PMC10978580"],["Boston University: rode borden","https://www.bu.edu/cas/magazine/spring10/golomb/"],["Cochrane: muziektherapie bij dementie","https://www.cochrane.org/CD003477/DEMENTIA_music-based-interventions-people-dementia"],["STA OP!: pijn en gedrag (BMC Geriatrics)","https://pmc.ncbi.nlm.nih.gov/articles/PMC3072328"],["Richtlijn antipsychotica bij dementie (2025)","https://richtlijnendatabase.nl/richtlijn/dementie_en_lichte_cognitieve_stoornissen_mild_cognitive_impairment_mci/behandeling_en_begeleiding_van_lichte_cognitieve_stoornissen_mci_en_dementie/medicatie_neuropsychiatrische_symptomen/antipsychotica_bij_dementie.html"],["ACHIEVE-studie hoortoestellen (The Lancet)","https://pubmed.ncbi.nlm.nih.gov/37478886/"],["Ontmoetingscentra vs dagbehandeling (Dröes)","https://research.vu.nl/en/publications/gecombineerde-ondersteuning-in-ontmoetingscentra-voor-mensen-met-/"],["Tovertafel en apathie (Frontiers in Neurology 2024)","https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2024.1455185/full"],["UZ Leuven: omgaan met dementie","https://www.uzleuven.be/nl/brochure/701833"]];
const TECH=[
['Nobi, slimme lamp','België en Nederland',"Ziet eruit als een gewone lamp. Detecteert een val en roept hulp in, geeft zacht licht als iemand 's nachts rechtop gaat zitten, en volgt het dag-nachtritme met het licht. De beelden worden in de lamp zelf verwerkt.","Gebruikt in woonzorgcentra; nu ook voor thuis. Nog geen grote gerandomiseerde studie bij dementie."],
['Valdetectie met radar, zonder camera','Internationaal (bijv. Vayyar)',"Een sensor aan de muur ziet via radiogolven of iemand valt, ook in de badkamer, en belt automatisch een contactpersoon. Geen knop of polsband nodig.","Technisch bewezen; weinig onderzoek specifiek bij dementie."],
['Zorgrobot Tessa','Nederland en België',"Een klein 'bloempotje' dat met spraak herinnert aan medicijnen, eten, drinken en afspraken. Familie stelt de berichten in via een app.","In Nederland krijgen ongeveer 1.500 thuiszorgcliënten ondersteuning van Tessa (Zorginstituut). Effectcijfers komen vooral van zorgaanbieders zelf."],
['Medido, medicijndispenser','Nederland, via de thuiszorg',"Geeft op tijd de juiste zakjes. Geeft elke 10 minuten een signaal en meldt het aan de zorg als de medicatie na 75 minuten niet gepakt is.","Minder geschikt bij ernstige verwardheid. In een studie bij Parkinson geen harde conclusie, wel mogelijk voordeel bij zwaardere patiënten."],
['Leefpatroonmonitoring (bijv. Sensara)','Nederland',"Sensoren in huis en in bed leren in een paar weken het normale ritme en melden afwijkingen: niet uit bed, 's nachts veel onrust, niet naar de keuken.","Mantelzorgers ervoeren meer rust en minder stress (HAN, 2025). Vooral voor mensen die alleen wonen."],
['Komp, scherm met één knop','Internationaal (Noorwegen)',"Familie stuurt foto's, berichten en videogesprekken naar een groot scherm met maar één draaiknop. Geen wachtwoorden voor de oudere.","Goed tegen eenzaamheid; bij gevorderde dementie kan een binnenkomend gesprek verwarrend of eng zijn."],
['Robotzeehond PARO, of een knuffel','Internationaal',"Een zacht robotdier dat reageert op aanraking en stem.","In een grote studie (415 deelnemers) beter dan gewone zorg voor stemming en onrust, maar alleen beter dan een gewone knuffel voor betrokkenheid. Een knuffel is dus een goedkoop alternatief."],
['Tovertafel','Verpleeghuizen, internationaal',"Spelletjes die op de tafel worden geprojecteerd: bladeren vegen, ballen tikken, bloemen laten groeien.","Kleinere studies laten minder apathie en meer sociaal contact zien."],
['Smartphone en smartwatch','Overal',"Locatie delen met familie, een seintje bij het verlaten van een ingesteld gebied (geofence), en valdetectie op sommige horloges.","Zeer bruikbaar in een vroeg stadium, zolang het toestel gedragen en opgeladen wordt."],
['Slimme speaker','Overal (Alexa, Google)',"Routines met gesproken herinneringen ('Het is 12 uur, tijd om te eten'), muziek op stem, videobellen met een scherm.","Handig, maar let op privacy en op verwarring door een 'stem zonder mens'."],
['Licht','Overal',"Meer daglicht overdag en gedimd, warm licht 's avonds.","Een Cochrane-review (2014) vond geen bewezen effect van lichttherapie; een latere review zag wel enig effect op slaap. Buiten wandelen overdag is in elk geval goed."]];
const APPNOW=['Voorlezen in 16 talen met de spraak van je eigen toestel: de tijd, het dagdeel, de datum en wat er straks gebeurt','Rustscherm dat de geruststelling ook uitspreekt, in de taal van de patiënt','QR-code op de alarmkaart: een hulpverlener scant hem en ziet meteen alle informatie','Hulp vragen via WhatsApp met één tik','Dagboek met overzicht voor de arts, muziek van vroeger, 80 landen'];
const APPNEXT=['Installeren op het beginscherm (zonder app store) met meldingen voor medicijnen en afspraken','Gedeelde familie-omgeving: iedereen ziet in realtime het dagboek, de taken en de medicijnen','Spraakherkenning: de patiënt vraagt "Welke dag is het?" en de app antwoordt','AI-assistent: beschrijf de situatie en krijg stap voor stap advies, plus samenvattingen voor de arts','Automatisch vertalen: familie typt in het Nederlands, de patiënt leest of hoort het in de eigen taal','Koppelingen met valdetectie (bijv. Nobi of radar), sensoren, medicijndispensers en smartwatches, via de software van die leveranciers, met partnerafspraken','GPS-melding als iemand een ingesteld gebied verlaat','Afspeellijsten koppelen aan muziekdiensten'];
const renderTech=()=>{$('tech').innerHTML=`<div class="grid">${TECH.map(([a,w,d,e])=>`<div class="tile"><b>${a}</b><br><span class="mut">${w}</span><p style="margin:6px 0">${d}</p><span class="mut"><b>Bewijs:</b> ${e}</span></div>`).join('')}</div>
<div class="card"><b>Wat de app nu al gebruikt</b><ul>${APPNOW.map(x=>`<li>${x}</li>`).join('')}</ul><b>Wat we technisch kunnen bouwen</b><ul>${APPNEXT.map(x=>`<li>${x}</li>`).join('')}</ul><p class="mut">Hulpmiddelen worden vaak (deels) vergoed: in België via het ziekenfonds, de VAPH of het OCMW; in Nederland via de gemeente (Wmo), de zorgverzekeraar of de thuiszorg.</p></div>`};

const renderGuide=()=>{renderTech();
$('gidsNav').innerHTML=GUIDE.map(g=>`<a class="btn small ghost" href="#gids" data-go="g-${g[0]}">${g[1]}</a>`).join('')+'<a class="btn small ghost" href="#gids" data-go="g-tech">Technologie</a><a class="btn small ghost" href="#gids" data-go="g-land">Hulp in jouw land</a>';
$('gids').innerHTML=GUIDE.map(([id,t,intro,yes,no,why])=>`<details id="g-${id}"><summary>${t}</summary><p>${intro}</p><div class="dd"><div class="yes"><h4 aria-level="3">Wel doen</h4><ul>${yes.map(x=>`<li>${x}</li>`).join('')}</ul></div><div class="no"><h4 aria-level="3">Niet doen</h4><ul>${no.map(x=>`<li>${x}</li>`).join('')}</ul></div></div><p class="why"><b>Waarom:</b> ${why}</p></details>`).join('');
const L=LOCAL[S.ctry];
$('localHelp').innerHTML=L?`<div class="grid">${L.map(([a,b])=>`<div class="tile"><b>${a}</b><br><span class="mut">${b}</span></div>`).join('')}</div>`:`<div class="card us"><b>Wij zijn de hulp.</b> Voor ${esc(C[S.ctry][0])} hebben we nog geen lokaal overzicht. Alles in deze app werkt overal: <a href="#watnu">Wat nu?</a>, deze gids, het dagboek, de alarmkaart en de muziek. Vraag bij je huisarts of gemeente naar dagopvang, thuiszorg en mantelzorgsteun. Noodnummer: <b class="tel">${esc(C[S.ctry][1])}</b>.</div>`;
$('bronnen').innerHTML=SRC.map(([t,u])=>`<li><a href="${u}">${t}</a></li>`).join('')};
document.addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(!g)return;e.preventDefault();const el=$(g.dataset.go);if(el){if(el.tagName==='DETAILS')el.open=true;el.scrollIntoView({behavior:'smooth',block:'start'})}});

/* ---------- medicatie ---------- */
const FORMS=['tablet','capsule','smelttablet','drank','druppels','pleister','pufje','injectie','zalf','zakje'];
const FOOD={'':'Maakt niet uit','met':'Met eten','voor':'Een half uur vóór het eten','na':'Na het eten','nuchter':'Op een lege maag','water':'Met een vol glas water'};
const SPOTS=['Bovenrug links','Bovenrug rechts','Onderrug links','Onderrug rechts','Bovenarm links','Bovenarm rechts','Borst links','Borst rechts'];
if(Array.isArray(S.meds)&&S.meds.length&&S.meds[0].t!==undefined){S.meds=S.meds.map((m,i)=>({id:'m'+i+Date.now(),n:m.n,dose:'',form:'tablet',times:[m.t],food:'',why:'',notes:'',stock:'',photo:''}))}
S.mlog=S.mlog||{};S.patch=S.patch||[];S.giver=S.giver||'';
const mid=()=>'m'+Math.random().toString(36).slice(2,9);
const tmin=t=>{const[a,b]=String(t).split(':').map(Number);return a*60+(b||0)};
const doseList=()=>S.meds.flatMap(m=>m.times.map(t=>({m,t,k:m.id+'@'+t}))).sort((a,b)=>tmin(a.t)-tmin(b.t));
const dayLog=d=>(S.mlog[d]=S.mlog[d]||{});
const nowMin=()=>{const d=new Date();return d.getHours()*60+d.getMinutes()};
const dueDoses=()=>{const L=S.mlog[today()]||{};const n=nowMin();return doseList().filter(x=>!L[x.k]&&n>=tmin(x.t)-30&&n<=tmin(x.t)+90)};
const img=(p,s)=>p?`<img src="${p}" alt="" style="width:${s}px;height:${s}px;object-fit:cover;border-radius:12px;flex:none">`:`<span style="width:${s}px;height:${s}px;border-radius:12px;background:var(--soft);flex:none;display:inline-flex;align-items:center;justify-content:center;color:var(--mut);font-size:12px">geen foto</span>`;
const daysLeft=m=>{const s=parseFloat(m.stock);return isNaN(s)||!m.times.length?null:Math.floor(s/m.times.length)};
const renderMeds=()=>{const L=dayLog(today());const n=nowMin();$('giver').value=S.giver;
$('doses').innerHTML=doseList().map(({m,t,k})=>{const st=L[k];const late=!st&&n>tmin(t)+60;
return `<div class="msg" style="align-items:flex-start;${late?'border-color:var(--red)':''}">${img(m.photo,64)}<span><b style="font-size:20px">${esc(t)}</b> · <b>${esc(m.n)}</b> ${esc(m.dose)}<br><span class="mut">${esc(m.form)}${m.food?' · '+esc(FOOD[m.food]):''}${m.notes?' · '+esc(m.notes):''}</span>
${st?`<br><b style="color:${st.s==='given'?'light-dark(#2f7d4f,#6fd19a)':'var(--red)'}">${st.s==='given'?'Gegeven':st.s==='refused'?'Geweigerd':'Overgeslagen'} om ${esc(st.at)}${st.by?' door '+esc(st.by):''}</b> <button class="x" style="font-size:15px;min-width:0" data-undo="${esc(k)}">ongedaan maken</button>`:
`${late?'<br><b style="color:var(--red)">Nog niet gegeven. Zie "Dosis vergeten" hieronder.</b>':''}<div class="row" style="margin-top:8px"><button class="small" data-dose="${esc(k)}" data-s="given">Gegeven</button><button class="small ghost" data-dose="${esc(k)}" data-s="refused">Geweigerd</button><button class="small ghost" data-dose="${esc(k)}" data-s="skip">Overgeslagen</button></div>`}</span></div>`}).join('')||'<p class="mut">Nog geen medicijnen. Voeg ze hieronder toe.</p>';
const tot=doseList().length;
$('adh').innerHTML=tot?Array.from({length:7},(_,i)=>dayOff(i)).map(d=>{const l=S.mlog[d]||{};const g=doseList().filter(x=>l[x.k]&&l[x.k].s==='given').length;const any=Object.keys(l).length;return `<div class="bar"><span>${fmt(d)}</span>${any?`<i style="width:${Math.round(g/tot*100)}%"></i>`:'<span class="mut">niet bijgehouden</span>'}<em style="color:var(--ink)">${any?g+'/'+tot:''}</em></div>`}).join(''):'';
$('stock').innerHTML=S.meds.filter(m=>m.stock!=='').map(m=>{const dl=daysLeft(m);return `<div class="msg"><span><b>${esc(m.n)}</b>: nog ${esc(m.stock)} stuks, genoeg voor ${dl} dagen</span>${dl!==null&&dl<=7?'<b style="color:var(--red)">Bestel nu bij de apotheek</b>':''}</div>`}).join('')||'<p class="mut">Vul bij een medicijn de voorraad in; de app telt af bij elke "Gegeven" en waarschuwt een week op voorhand.</p>';
const hasPatch=S.meds.some(m=>m.form==='pleister');
if(hasPatch){const recent=S.patch.filter(p=>p.d>=dayOff(13));const used=new Set(recent.map(p=>p.spot));const free=SPOTS.filter(s=>!used.has(s));
$('patchBox').innerHTML=`<h3>Pleisterwissel</h3><div class="card"><p style="margin-top:0">Plak de pleister elke keer op een andere plek. Bij rivastigmine zegt de bijsluiter: niet binnen 14 dagen op dezelfde plek, en eerst de oude pleister verwijderen.</p><p><b>Voorstel vandaag:</b> ${esc(free[0]||'kies de plek die het langst geleden is')}</p><div class="row"><select id="spot">${SPOTS.map(s=>`<option ${s===free[0]?'selected':''}>${s}</option>`).join('')}</select><button class="small" id="patchDone">Vandaag geplakt</button></div><p class="mut">Laatste 14 dagen: ${recent.length?recent.map(p=>fmt(p.d)+': '+esc(p.spot)).join(' · '):'nog niets genoteerd'}</p></div>`;
$('patchDone').onclick=()=>{S.patch=S.patch.filter(p=>p.d!==today());S.patch.push({d:today(),spot:$('spot').value});S.patch=S.patch.slice(-40);save();renderMeds();toast('Pleisterplek genoteerd')}}else $('patchBox').innerHTML='';
$('medList').innerHTML=S.meds.map(m=>`<div class="msg" style="align-items:flex-start">${img(m.photo,56)}<span><b>${esc(m.n)}</b> ${esc(m.dose)}<br><span class="mut">${esc(m.form)} · ${m.times.map(esc).join(', ')}${m.food?' · '+esc(FOOD[m.food]):''}${m.why?'<br>Waarvoor: '+esc(m.why):''}</span></span><button class="small ghost" data-edit="${esc(m.id)}">Wijzig</button></div>`).join('');
if(!$('mForm').options.length){$('mForm').innerHTML=FORMS.map(f=>`<option>${f}</option>`).join('');$('mFood').innerHTML=Object.entries(FOOD).map(([k,v])=>`<option value="${k}">${v}</option>`).join('')}
$('medTips').innerHTML=MEDTIPS.map(([t,l])=>`<details><summary>${t}</summary><ul>${l.map(x=>`<li>${x}</li>`).join('')}</ul></details>`).join('');
renderDue()};
const renderDue=()=>{const due=dueDoses();const el=$('dueCard');if(!el)return;el.hidden=!due.length;
el.innerHTML=due.length?`<div style="font-size:26px;font-weight:700">${esc(tx('meds'))}</div><div class="row" style="margin:10px 0">${due.map(({m})=>`<span style="display:flex;gap:10px;align-items:center">${img(m.photo,72)}<b style="font-size:20px">${esc(m.n)}</b></span>`).join('')}</div><a class="btn small ghost" href="#medicatie">Afvinken</a>`:''};
document.addEventListener('click',e=>{const b=e.target.closest('[data-dose],[data-undo],[data-edit]');if(!b)return;const L=dayLog(today());
if(b.dataset.dose){const k=b.dataset.dose;const d=new Date();L[k]={s:b.dataset.s,at:d.toLocaleTimeString('nl-BE',{hour:'2-digit',minute:'2-digit'}),by:S.giver};
const m=S.meds.find(x=>k.startsWith(x.id+'@'));if(m&&b.dataset.s==='given'&&m.stock!==''&&!isNaN(parseFloat(m.stock)))m.stock=String(Math.max(0,parseFloat(m.stock)-1));save();renderMeds();toast(b.dataset.s==='given'?'Genoteerd als gegeven':'Genoteerd')}
else if(b.dataset.undo){const k=b.dataset.undo;const m=S.meds.find(x=>k.startsWith(x.id+'@'));if(L[k]&&L[k].s==='given'&&m&&m.stock!==''&&!isNaN(parseFloat(m.stock)))m.stock=String(parseFloat(m.stock)+1);L[k]=null;save();renderMeds()}
else if(b.dataset.edit){const m=S.meds.find(x=>x.id===b.dataset.edit);if(!m)return;$('mId').value=m.id;$('mName').value=m.n;$('mDose').value=m.dose;$('mForm').value=m.form;$('mTimes').value=m.times.join(', ');$('mFood').value=m.food;$('mWhy').value=m.why;$('mNotes').value=m.notes;$('mStock').value=m.stock;$('mPhotoPrev').innerHTML=img(m.photo,64);$('mPhotoPrev').dataset.p=m.photo||'';$('medAdd').open=true;$('mDel').hidden=false;$('medAdd').scrollIntoView({behavior:'smooth'})}});
$('giver').onchange=()=>{S.giver=$('giver').value.trim();save()};
const clearMedForm=()=>{['mId','mName','mDose','mTimes','mWhy','mNotes','mStock'].forEach(i=>$(i).value='');$('mForm').value='tablet';$('mFood').value='';$('mPhotoPrev').innerHTML='';$('mPhotoPrev').dataset.p='';$('mDel').hidden=true;$('mPhoto').value=''};
$('mPhoto').onchange=()=>{const f=$('mPhoto').files[0];if(!f)return;const r=new FileReader();r.onload=()=>{const im=new Image();im.onload=()=>{const c=document.createElement('canvas');const sc=Math.min(1,180/Math.max(im.width,im.height));c.width=Math.round(im.width*sc);c.height=Math.round(im.height*sc);c.getContext('2d').drawImage(im,0,0,c.width,c.height);const u=c.toDataURL('image/jpeg',.7);$('mPhotoPrev').dataset.p=u;$('mPhotoPrev').innerHTML=img(u,64)};im.src=r.result};r.readAsDataURL(f)};
$('mSave').onclick=e=>{e.preventDefault();const n=$('mName').value.trim();if(!n){toast('Vul de naam van het medicijn in');return}
const times=$('mTimes').value.split(/[,;\s]+/).map(x=>x.replace('.',':').replace('u',':00').trim()).filter(x=>/^\d{1,2}:\d{2}$/.test(x)).map(x=>x.padStart(5,'0'));
if(!times.length){toast('Vul minstens één tijd in, bijv. 08:00, 20:00');return}
const o={id:$('mId').value||mid(),n,dose:$('mDose').value.trim(),form:$('mForm').value,times,food:$('mFood').value,why:$('mWhy').value.trim(),notes:$('mNotes').value.trim(),stock:$('mStock').value.trim(),photo:$('mPhotoPrev').dataset.p||''};
const i=S.meds.findIndex(x=>x.id===o.id);if(i>=0)S.meds[i]=o;else S.meds.push(o);save();clearMedForm();$('medAdd').open=false;renderMeds();renderCard();toast('Medicijn opgeslagen')};
$('mDel').onclick=e=>{e.preventDefault();twice($('mDel'),'Verwijder dit medicijn',()=>{S.meds=S.meds.filter(x=>x.id!==$('mId').value);save();clearMedForm();renderMeds();renderCard()})};
const medText=()=>`MEDICATIEOVERZICHT ${S.name} (${T[S.type].n})\nOpgemaakt: ${today()}\n\n`+S.meds.map(m=>`- ${m.n} ${m.dose} (${m.form})\n  Tijden: ${m.times.join(', ')}${m.food?'\n  '+FOOD[m.food]:''}${m.why?'\n  Waarvoor: '+m.why:''}${m.notes?'\n  Let op: '+m.notes:''}`).join('\n')+`\n\nLet op: ${T[S.type].card}\nContact: ${S.carer} ${S.phone}`;
$('copyMeds').onclick=()=>copyText(medText(),'Medicatieoverzicht gekopieerd');
const MEDTIPS=[
['Als hij of zij het medicijn weigert',['Niet dwingen of in discussie gaan.','Probeer het 15 tot 30 minuten later opnieuw, of laat iemand anders het aanbieden.','Kort uitleggen helpt soms: "Dit is voor je hart."','Zoek de reden: moeite met slikken, misselijkheid, een te grote pil, wantrouwen of pijn in de mond.','Nooit stiekem in eten of drinken doen zonder afspraak met de arts en apotheker. Dat moet samen besproken en vastgelegd worden.','Noteer elke weigering. Gebeurt het vaak, vraag de arts of het medicijn nodig blijft of anders kan (bijv. drank of pleister).']],
['Slikken lukt niet goed',['Niet zomaar fijnmaken, breken of capsules openmaken: sommige tabletten werken vertraagd of beschermen de maag, en fijnmaken kan dan gevaarlijk zijn.','Vraag de apotheker of het mag, of naar een drank, smelttablet of pleister.','Rechtop zitten, eerst een slokje water, één tablet tegelijk.','Alleen in een lepel yoghurt of appelmoes als de apotheker zegt dat het mag.']],
['Dosis vergeten of per ongeluk dubbel gegeven',['Geef nooit zomaar een dubbele dosis om een vergeten dosis in te halen.','Kijk in de bijsluiter of bel de apotheek. In België vind je de apotheek van wacht via 0903 99 000; in Nederland via de huisartsenpost.','Te veel ingenomen of twijfel over vergiftiging? In België: Antigifcentrum 070 245 245. Anders: bel de huisarts of het noodnummer.','Parkinsonmedicijnen: geef de vergeten dosis zo snel mogelijk, tenzij de volgende bijna moet.']],
['Bijwerkingen om op te letten',['<b>Middelen voor het geheugen</b> (donepezil, rivastigmine, galantamine): misselijkheid, braken, diarree, minder eetlust, trage hartslag, duizeligheid of flauwvallen. Bij flauwvallen of een heel trage pols: bel de arts.','<b>Memantine</b>: duizeligheid, hoofdpijn, sufheid, verstopping.','<b>Parkinsonmedicijnen</b>: misselijkheid, duizelig bij opstaan, meer hallucinaties of verwardheid.','<b>Antipsychotica</b>: sufheid, vallen, stijfheid, slikproblemen. Bij Lewy body of parkinsondementie kan een heftige reactie optreden: direct de arts bellen.','<b>Slaap- en kalmeringsmiddelen</b>: vallen, verwardheid, sufheid overdag.','Iets nieuws na een nieuw medicijn of een hogere dosis? Noteer het in het dagboek en bespreek het.']],
['Medicijnen die verwardheid kunnen verergeren',['Sommige middelen tegen blaasklachten, oudere allergiepillen, sommige middelen tegen misselijkheid of depressie (anticholinerge middelen).','Slaap- en kalmeringsmiddelen.','Sterke pijnstillers zoals opioïden, vooral bij de start of bij een hogere dosis.','Ook vrij verkrijgbare middelen tellen mee: vraag de apotheker voordat je iets nieuws geeft.']],
['Elk jaar een medicatiecontrole',['Vraag huisarts of apotheker om alle medicijnen samen na te kijken.','Neem alle doosjes, druppels, pufjes, zalven, vitamines en kruiden mee.','Vraag: wat is nog nodig, wat kan minder of stoppen, wat geeft vallen of verwardheid?','In België houdt de huisapotheker het medicatieschema bij; in Nederland de apotheek het medicatieoverzicht.']],
['Veilig bewaren',['Achter slot, en alleen de dosis van vandaag in zicht.','Niet in de badkamer: warmte en vocht beschadigen medicijnen.','Koelkastmedicijnen apart en herkenbaar.','Gestopte of vervallen medicijnen terug naar de apotheek.','Een weekdoos of medicijnrol van de apotheek voorkomt vergissingen.']],
['Pleisters',['Eerst de oude pleister verwijderen; nooit twee tegelijk, tenzij zo voorgeschreven.','Elke dag rond hetzelfde uur.','Op een schone, droge, onbehaarde plek; elke keer een andere plek (zie Pleisterwissel).','Peutert hij of zij hem eraf? Plak hem op de rug, buiten handbereik.','Niet knippen, niet verwarmen (geen kruik, bad of sauna erop).','Gebruikte pleister dubbelvouwen en veilig weggooien.']],
['Ziekenhuis, opname of een oppas',['Kopieer het medicatieoverzicht en neem de eigen medicijnen mee.','Zeg welke medicijnen precies op tijd moeten (bijv. levodopa).','Vraag bij ontslag uitdrukkelijk: wat is er veranderd, gestopt of nieuw?','Geef de oppas het overzicht en laat zien hoe je afvinkt in de app.']],
['Op reis',['Neem extra medicijnen mee voor een paar dagen, in de handbagage.','Neem het medicatieoverzicht mee, ook in het Engels.','Bij tijdverschil: vraag de apotheker hoe je de tijden verschuift, zeker bij parkinsonmedicijnen of insuline.']]];

/* ---------- kleine details: contacten, afspraken, noodplan, tas, drinken ---------- */
S.contacts=S.contacts||[{n:'Huisarts',who:'',tel:''},{n:'Apotheek',who:'',tel:''},{n:'Thuisverpleging',who:'',tel:''},{n:'Zorgcoördinator of casemanager',who:'',tel:''},{n:'Buur met reservesleutel',who:'',tel:''}];
S.appts=S.appts||[];S.plan=S.plan||{};S.bag=S.bag||{};S.drink=S.drink||{};
const PLAN=[['pl1','Wie neemt het over als ik ziek word of uitval? (naam en telefoon)'],['pl2','Waar liggen de sleutels, de medicijnen en de medicijnlijst?'],['pl3','Wat moet iemand weten voor de eerste 24 uur? (eten, toilet, slapen, medicijnen)'],['pl4','Wat kalmeert, en wat maakt onrustig?'],['pl5','Belangrijke afspraken met de dokter of de zorg']];
const BAG=['Alarmkaart en identiteitskaart','Medicatieoverzicht (kopie) en de eigen medicijnen','Bril, hoorapparaat, batterijen en kunstgebit met doosje','Telefoon en oplader','Gemakkelijke kleren, pantoffels met stevige zool','Toiletspullen','Iets vertrouwds: foto, knuffel, eigen kussen of deken','Het blad "Dit ben ik" voor het personeel','Een notitieboekje voor vragen aan de arts'];
const renderExtras=()=>{
$('contacts').innerHTML=S.contacts.map((c,i)=>`<div class="msg" style="flex-wrap:wrap"><b style="flex:1 1 100%">${esc(c.n)}</b><input data-ci="${i}" data-cf="who" placeholder="Naam" value="${esc(c.who)}" style="flex:1 1 140px"><input data-ci="${i}" data-cf="tel" placeholder="Telefoon" inputmode="tel" value="${esc(c.tel)}" style="flex:1 1 140px">${c.tel?`<a class="btn small" href="tel:${esc(c.tel.replace(/[^\d+]/g,''))}">Bel</a>`:''}</div>`).join('');
const up=S.appts.filter(a=>a.d>=today()).sort((a,b)=>(a.d+a.t).localeCompare(b.d+b.t));
$('appts').innerHTML=up.map(a=>`<li><span><b>${fmt(a.d)} ${esc(a.t)}</b> ${esc(a.w)}${a.where?' <span class="mut">· '+esc(a.where)+'</span>':''}</span><button class="x" data-da="${esc(a.d+a.t+a.w)}" aria-label="Verwijder">×</button></li>`).join('')||'<li class="mut">Geen afspraken gepland.</li>';
$('plan').innerHTML=PLAN.map(([id,l])=>`<label for="${id}">${l}</label><textarea id="${id}" style="min-height:60px">${esc(S.plan[id]||'')}</textarea>`).join('');
$('bag').innerHTML=BAG.map((x,i)=>`<li><input type="checkbox" data-bag="${i}" ${S.bag[i]?'checked':''} aria-label="Ingepakt"><span>${x}</span></li>`).join('');
const g=S.drink[today()]||0;$('drinkN').textContent=g;$('drinkBar').style.width=Math.min(100,g/8*100)+'%'};
document.addEventListener('change',e=>{const d=e.target.dataset;if(d.ci!=null){S.contacts[d.ci][d.cf]=e.target.value.trim();save();renderExtras()}if(d.bag!=null){S.bag[d.bag]=e.target.checked;save()}});
document.addEventListener('click',e=>{const d=e.target.dataset;if(d.da!=null){S.appts=S.appts.filter(a=>a.d+a.t+a.w!==d.da);save();renderExtras();renderToday()}});
$('apptForm').onsubmit=e=>{e.preventDefault();const w=$('apW').value.trim();if(!w||!$('apD').value)return;S.appts.push({d:$('apD').value,t:$('apT').value||'',w,where:$('apWhere').value.trim()});['apW','apWhere'].forEach(i=>$(i).value='');save();renderExtras();renderToday();toast('Afspraak toegevoegd')};
$('addContact').onclick=()=>{S.contacts.push({n:$('cNew').value.trim()||'Contact',who:'',tel:''});$('cNew').value='';save();renderExtras()};
const readPlan=()=>PLAN.forEach(([id])=>S.plan[id]=$(id).value.trim());
const planText=()=>`NOODPLAN: als ${S.carer} uitvalt\nVoor de zorg van ${S.name} (${T[S.type].n})\n\n`+PLAN.map(([id,l])=>`${l}\n${S.plan[id]||'-'}`).join('\n\n')+'\n\nMedicijnen:\n'+S.meds.map(m=>`- ${m.n} ${m.dose}: ${m.times.join(', ')}`).join('\n');
$('savePlan').onclick=()=>{readPlan();save();toast('Noodplan opgeslagen')};
$('copyPlan').onclick=()=>{readPlan();save();copyText(planText(),'Noodplan gekopieerd: stuur het naar wie het overneemt')};
$('drinkP').onclick=()=>{S.drink[today()]=(S.drink[today()]||0)+1;save();renderExtras()};
$('drinkM').onclick=()=>{S.drink[today()]=Math.max(0,(S.drink[today()]||0)-1);save();renderExtras()};

/* ---------- taal van de familie ---------- */
const UI={
nl:[['Vandaag','Medicijn','Dagboek','Wat nu?','Gids','Familie','Meer'],{h_med:'Medicatie',h_dag:'Dagboek',h_watnu:'Wat nu?',h_gids:'Gids: begrijpen en doen',h_fam:'Familie',h_meer:'Meer hulp',h_inst:'Instellen',h_mus:'Muziek van vroeger'},'','Nederlands'],
fr:[['Aujourd’hui','Médic.','Journal','Que faire ?','Guide','Famille','Plus'],{h_med:'Médicaments',h_dag:'Journal',h_watnu:'Que faire ?',h_gids:'Guide : comprendre et agir',h_fam:'Famille',h_meer:'Plus d’aide',h_inst:'Réglages',h_mus:'Musique d’autrefois'},'« Que faire ? » est entièrement traduit. Le reste du contenu est encore en néerlandais ; la traduction complète est en cours.','Français'],
en:[['Today','Meds','Diary','What now?','Guide','Family','More'],{h_med:'Medication',h_dag:'Diary',h_watnu:'What now?',h_gids:'Guide: understand and act',h_fam:'Family',h_meer:'More help',h_inst:'Settings',h_mus:'Music from the old days'},'"What now?" is fully translated. Other content is still in Dutch; full translation is in progress.','English'],
de:[['Heute','Medis','Tagebuch','Was tun?','Ratgeber','Familie','Mehr'],{h_med:'Medikamente',h_dag:'Tagebuch',h_watnu:'Was tun?',h_gids:'Ratgeber: verstehen und handeln',h_fam:'Familie',h_meer:'Mehr Hilfe',h_inst:'Einstellungen',h_mus:'Musik von früher'},'Ein Teil der Inhalte ist noch auf Niederländisch. Die vollständige Übersetzung folgt.','Deutsch'],
es:[['Hoy','Medic.','Diario','¿Qué hago?','Guía','Familia','Más'],{h_med:'Medicación',h_dag:'Diario',h_watnu:'¿Qué hago?',h_gids:'Guía: entender y actuar',h_fam:'Familia',h_meer:'Más ayuda',h_inst:'Ajustes',h_mus:'Música de antes'},'Parte del contenido sigue en neerlandés. La traducción completa está en curso.','Español'],
tr:[['Bugün','İlaç','Günlük','Ne yapmalı?','Rehber','Aile','Daha'],{h_med:'İlaçlar',h_dag:'Günlük',h_watnu:'Ne yapmalı?',h_gids:'Rehber: anlamak ve yapmak',h_fam:'Aile',h_meer:'Daha fazla yardım',h_inst:'Ayarlar',h_mus:'Eski günlerin müziği'},'İçeriğin bir kısmı hâlâ Felemenkçe. Tam çeviri hazırlanıyor.','Türkçe'],
ar:[['اليوم','الدواء','اليوميات','ماذا أفعل؟','الدليل','العائلة','المزيد'],{h_med:'الأدوية',h_dag:'اليوميات',h_watnu:'ماذا أفعل؟',h_gids:'الدليل: افهم وتصرّف',h_fam:'العائلة',h_meer:'مساعدة إضافية',h_inst:'الإعدادات',h_mus:'موسيقى الزمن الجميل'},'جزء من المحتوى ما زال بالهولندية. الترجمة الكاملة قيد الإعداد.','العربية']};
S.flang=S.flang||'nl';
const applyUI=()=>{applySetupLanguage();const U=UI[S.flang]||UI.nl;document.querySelectorAll('nav a').forEach((a,i)=>{const t=a.lastChild;if(t&&t.nodeType===3)t.textContent=U[0][i]||t.textContent;a.dir='auto'});
document.querySelectorAll('[data-i18n]').forEach(el=>{const k=el.dataset.i18n;if(U[1][k]){el.textContent=U[1][k];el.dir='auto'}});
$('transNote').hidden=true;$('aiNote').hidden=S.flang==='nl';document.documentElement.lang=S.flang;document.documentElement.dir=RTL.includes(S.flang)?'rtl':'ltr';setTimeout(applyTR,0)};
const SITX={
fr:{intro:'Adapté à cette forme de démence. Choisissez ce qui se passe maintenant : des étapes courtes, pour quand on n’arrive plus à réfléchir.',tag:'pour cette forme',em:'Urgence : inconscient, essoufflé, chute grave avec blessure à la tête, ou soudain incapable de parler ou de bouger : appelez le',emn:'le numéro d’urgence',
hall:['Voit des choses qui ne sont pas là',["Restez calme et ne discutez pas : pour lui ou elle, c'est réel.","Demandez si c'est effrayant. Si non, il n'y a souvent rien à faire.","Reconnaissez le ressenti : « Je ne le vois pas, mais je te crois. Je reste avec toi. »","Allumez plus de lumière ; vérifiez les ombres, les manteaux accrochés, les motifs chargés ou les miroirs.","Proposez une distraction ou changez de pièce ensemble.","Nouveau, plus fréquent ou angoissant ? Appelez le médecin. Ne donnez jamais de calmant ou d'antipsychotique de votre propre initiative : montrez la carte d'alerte."]],
herken:['Ne me reconnaît pas ou pense que je suis quelqu’un d’autre',["Cela peut faire partie de la maladie. Cela ne dit rien de votre lien.","N'essayez pas de convaincre ou de corriger.","Sortez un instant et revenez. Saluez depuis le couloir et dites votre prénom : une voix est souvent mieux reconnue qu'un visage.","Utilisez « Qui est qui » sur l'écran Aujourd'hui."]],
fluct:['Soudain beaucoup plus somnolent ou confus qu’hier',["Les fluctuations font partie de cette maladie et peuvent durer des heures ou des jours.","Mais est-ce bien pire que d'habitude ? Pensez à une infection, au manque de boisson, à la constipation, à la douleur ou à un nouveau médicament : appelez le médecin le jour même.","Lors d'une mauvaise journée : peu de demandes, beaucoup de repos, reporter les projets.","Notez-le dans le journal."]],
droom:['Frappe, donne des coups ou crie pendant le sommeil',["C'est le trouble du comportement en sommeil paradoxal : les rêves sont vécus physiquement.","Ne réveillez pas en le saisissant. Parlez calmement, à distance.","Sécurisez le lit : lit bas, table de nuit et objets pointus éloignés. Parfois, dormir séparément est plus sûr.","Parlez-en au neurologue ; il existe des traitements."]],
duizel:['Vertiges en se levant',["La tension peut chuter fortement en se levant.","Levez-vous par étapes : couché, puis assis en attendant un peu, puis debout.","Buvez suffisamment au cours de la journée, sauf avis contraire du médecin.","Faites mesurer la tension couché et debout."]],
slik:["Fait des fausses routes",["Mangez assis bien droit, par petites bouchées, calmement et sans distraction.","Restez assis encore 20 minutes après le repas.","Tousse souvent en mangeant ou en buvant, ou a déjà eu une pneumonie ? Demandez un logopède."]],
levo:['Le médicament contre Parkinson est en retard ou oublié',["Donnez la dose dès que vous le remarquez, sauf si la suivante est presque due. En cas de doute, appelez la pharmacie.","En cas d'hospitalisation : dites tout de suite que la lévodopa doit être donnée à l'heure exacte et apportez ses médicaments.","Programmez un réveil ou un distributeur de médicaments aux heures fixes."]],
herhaal:['Pose sans cesse la même question',["Répondez calmement et brièvement, comme si c'était la première fois.","Écrivez la réponse sur une grande feuille ou un tableau (« Aujourd'hui, Sara vient à 14 h »).","Souvent, c'est de l'inquiétude : demandez ce qu'il ou elle ressent.","S'éloigner un moment pour souffler, c'est bien aussi."]],
wan:['Accuse quelqu’un de vol',["Ne discutez pas ; pour lui ou elle, c'est réel.","Aidez à chercher : « C'est embêtant que tu l'aies perdu. Je t'aide à chercher. »","Connaissez les cachettes habituelles ; gardez des clés et un portefeuille de réserve.","Si cela devient intense ou angoissant, parlez-en au médecin."]],
was:['Refuse de se laver ou de s’habiller',["Choisissez le meilleur moment de la journée et ne forcez pas.","Chauffez la salle de bain et respectez l'intimité ; une serviette sur les épaules.","Préparez les vêtements dans le bon ordre.","Nommez une étape à la fois. Ça ne marche pas ? Réessayez plus tard, ou laissez quelqu'un d'autre aider."]],
vermist:['Est parti ou a disparu',["Cherchez brièvement dans la maison et juste autour, mais n'attendez pas longtemps.","Appelez la police ou le numéro d'urgence et dites qu'il s'agit d'une personne atteinte de démence.","Donnez une photo récente et la description des vêtements.","Pensez aux anciennes adresses : ancienne maison, travail, église ou mosquée, magasin préféré.","Prévention : traceur GPS, carte d'identité dans le manteau, prévenir les voisins."]],
beroerte:['Visage soudain de travers, bras faible ou parole confuse',["Cela peut être un AVC. Appelez immédiatement le numéro d'urgence.","Notez l'heure du début : cela détermine le traitement.","Ne donnez rien à manger ni à boire."]],
emo:['Pleure ou rit soudain sans raison',["Cela peut venir des lésions cérébrales et ne veut pas forcément dire que la personne ressent cela.","Restez calme, distrayez et parlez d'autre chose.","Si c'est fréquent ou s'il ou elle est aussi triste, parlez-en au médecin ; il existe un traitement."]],
ontrem:['Se comporte de façon inappropriée en public',["Restez calme, ne corrigez pas durement ; emmenez-le ou la calmement vers un endroit plus tranquille.","Ayez une carte sur vous : « Mon proche est atteint de démence. Merci de votre compréhension. »","Évitez les situations déclencheuses ; gardez les sorties courtes.","Parlez des comportements répétés au spécialiste."]],
eten:['Mange trop, seulement sucré ou toujours la même chose',["Servez de petites portions et rangez les sucreries hors de vue.","Repas à heures fixes ; des en-cas sains à portée de main.","Attention aux fausses routes s'il ou elle mange vite : coupez en petits morceaux."]],
geld:["Dépense de l'argent ou se fait escroquer",["Organisez une procuration bancaire et des limites plus basses.","Bloquez les appels inconnus et le démarchage téléphonique.","Un petit porte-monnaie avec peu d'argent liquide.","Voyez avec la banque ou un notaire ce qu'il faut faire."]],
apathie:['Ne fait plus rien de lui-même',["C'est la maladie, pas de la paresse.","Commencez ensemble : « Viens, on met la table » plutôt qu'une question.","Choisissez des activités simples et familières, à heures fixes."]],
avond:['Agité ou anxieux, surtout le soir',["Vérifiez l'essentiel : douleur, faim, soif, toilettes, trop chaud ou trop froid.","Moins de stimulations : télé éteinte, musique douce, lumière allumée avant qu'il fasse noir.","Parlez doucement, en phrases courtes, une chose à la fois.","Utilisez ensemble le bouton de calme ou la musique d'autrefois."]],
delier:['Soudain beaucoup plus confus (en quelques heures ou jours)',["Cela peut être un délire : une confusion aiguë due à une infection, à la déshydratation, à la constipation, à la douleur ou à des médicaments.","Appelez le médecin le jour même.","Restez présent, assurez de la lumière le jour et mettez lunettes et appareil auditif."]],
val:['Est tombé',["Ne relevez pas tout de suite. Vérifiez d'abord : douleur, tête cognée, répond-il ou elle ?","Blessure à la tête, impossible de se lever ou prend des anticoagulants ? Appelez le médecin ou le numéro d'urgence.","Notez la chute et ce qui s'est passé avant.","Demandez un kinésithérapeute ou un ergothérapeute pour éviter de nouvelles chutes."]],
naarhuis:['Veut « rentrer à la maison » alors qu’il ou elle y est',["« La maison » est souvent un sentiment de sécurité, pas une adresse.","Demandez : « Parle-moi de la maison. » Parlez de la maison d'enfance.","Offrez du réconfort et du familier : un thé, de la musique, un album photo.","Une petite promenade peut aider ; rentrez ensuite ensemble « à la maison »."]],
zh:["Doit aller à l'hôpital ou aux urgences",["Emportez la carte d'alerte, la liste des médicaments et le résumé du journal.","Dites tout de suite de quelle forme de démence il s'agit et ce que le personnel doit savoir.","Demandez si vous pouvez rester ; un visage familier évite la confusion.","Demandez quels médicaments peuvent aggraver la confusion."]],
op:["Je n'en peux plus",["Vous n'êtes pas obligé de faire cela seul.","Appelez aujourd'hui une ligne d'aide (voir Plus, Lignes d'aide).","Demandez au médecin traitant un coordinateur de soins et des soins de répit.","Notez des tâches concrètes dans Famille et envoyez un message tout prêt."]]},
en:{intro:'Tailored to this form of dementia. Choose what is happening now: short steps for when you cannot think straight.',tag:'for this form',em:'Emergency: unconscious, short of breath, a bad fall with a head injury, or suddenly unable to speak or move: call',emn:'the emergency number',
hall:['Sees things that are not there',["Stay calm and do not argue: for them it is real.","Ask whether it is frightening. If not, often nothing needs to be done.","Acknowledge the feeling: \"I can't see it, but I believe you see it. I'll stay with you.\"","Turn on more light; check for shadows, coats on hooks, busy patterns or mirrors.","Offer a distraction or move to another room together.","New, more frequent or frightening? Call the doctor. Never give a sedative or antipsychotic on your own: show the alert card."]],
herken:['Does not recognise me or thinks I am someone else',["This can be part of the illness. It says nothing about your bond.","Do not try to convince or correct.","Step out and come back. Greet from the hallway and say your name: a voice is often recognised better than a face.","Use \"Who is who\" on the Today screen."]],
fluct:['Suddenly much drowsier or more confused than yesterday',["Fluctuations are part of this illness and can last hours or days.","But is it much worse than usual? Think of infection, too little to drink, constipation, pain or a new medicine: call the doctor the same day.","On a bad day: few demands, lots of rest, postpone plans.","Note it in the diary."]],
droom:['Hits, kicks or shouts during sleep',["This is REM sleep behaviour disorder: dreams are acted out.","Do not wake them by grabbing. Speak calmly, from a distance.","Make the bed safe: low bed, bedside table and sharp objects away. Sometimes sleeping apart is safer.","Discuss it with the neurologist; there are treatments."]],
duizel:['Dizzy when standing up',["Blood pressure can drop sharply when standing up.","Stand up in steps: lying, then sitting and waiting a moment, then standing.","Drink enough throughout the day, unless the doctor says otherwise.","Have blood pressure measured lying and standing."]],
slik:['Chokes when eating or drinking',["Eat sitting upright, small bites, calmly and without distraction.","Stay upright for 20 minutes after eating.","Coughs often when eating or drinking, or has had pneumonia? Ask for a speech and language therapist."]],
levo:['Parkinson medicine is late or forgotten',["Give the dose as soon as you notice, unless the next one is almost due. In doubt, call the pharmacy.","In hospital: say straight away that levodopa must be given exactly on time, and bring their own medicines.","Set an alarm or medication dispenser for the fixed times."]],
herhaal:['Keeps asking the same question',["Answer calmly and briefly, as if it is the first time.","Write the answer on a large note or whiteboard (\"Today Sara comes at 2 pm\").","Often there is worry behind it: ask about the feeling.","Stepping away for a moment to breathe is fine too."]],
wan:['Accuses someone of stealing',["Do not argue; it feels real to them.","Help search: \"How annoying that you've lost it. I'll help you look.\"","Know the usual hiding places; keep spare keys and a spare wallet.","If it becomes intense or frightening, talk to the doctor."]],
was:['Refuses to wash or get dressed',["Choose the best moment of the day and do not force it.","Warm the bathroom and give privacy; a towel over the shoulders.","Lay out clothes in the right order.","Name one step at a time. Not working? Try again later, or let someone else help."]],
vermist:['Has wandered off or is missing',["Search the house and just around it briefly, but do not wait long.","Call the police or the emergency number and say it is a person with dementia.","Give a recent photo and a description of the clothes.","Think of old addresses: former home, work, church or mosque, favourite shop.","Prevent it: GPS device, ID in the coat, tell the neighbours."]],
beroerte:['Sudden drooping face, weak arm or slurred speech',["This may be a stroke. Call the emergency number immediately.","Note when it started: it determines the treatment.","Give nothing to eat or drink."]],
emo:['Suddenly cries or laughs for no reason',["This can come from the brain damage and does not necessarily mean the person feels that way.","Stay calm, distract and talk about something else.","If it happens often or they also seem low, talk to the doctor; there is treatment."]],
ontrem:['Behaves inappropriately in public',["Stay calm, do not correct harshly; calmly take them somewhere quieter.","Carry a card: \"My relative has dementia. Thank you for your understanding.\"","Avoid triggering situations; keep outings short.","Discuss recurring behaviour with the specialist."]],
eten:['Eats too much, only sweet things or always the same',["Serve small portions and keep sweets out of sight.","Fixed mealtimes; healthy snacks within reach.","Watch for choking when eating fast: cut food into small pieces."]],
geld:['Spends money or is being scammed',["Arrange a (bank) power of attorney and lower limits.","Block unknown callers and telephone sales.","A small wallet with little cash.","Ask the bank or a notary what is needed."]],
apathie:['No longer does anything on their own',["This is the illness, not laziness.","Start together: \"Come, let's set the table\" instead of a question.","Choose simple, familiar activities at fixed times."]],
avond:['Restless or anxious, especially in the evening',["Check the basics: pain, hunger, thirst, toilet, too hot or too cold.","Fewer stimuli: TV off, calm music, lights on before it gets dark.","Speak softly, in short sentences, one thing at a time.","Use the calm button or the old-time music together."]],
delier:['Suddenly much more confused (within hours or days)',["This may be delirium: acute confusion from infection, dehydration, constipation, pain or medicines.","Call the doctor the same day.","Stay with them, keep it light during the day, and make sure glasses and hearing aids are in."]],
val:['Has fallen',["Do not lift them straight away. First check: pain, head injury, responsive?","Head injury, unable to stand or on blood thinners? Call the doctor or the emergency number.","Note the fall and what happened before.","Ask for a physiotherapist or occupational therapist to prevent new falls."]],
naarhuis:['Wants to "go home" while already at home',["\"Home\" is often a feeling of safety, not an address.","Ask: \"Tell me about home.\" Talk about their childhood home.","Offer comfort and something familiar: tea, music, a photo album.","A short walk can help; then come \"home\" together."]],
zh:['Needs to go to hospital or the emergency department',["Bring the alert card, the medication list and the diary summary.","Say straight away which form of dementia it is and what staff need to know.","Ask whether you can stay; a familiar face prevents confusion.","Ask which medicines can make confusion worse."]],
op:["I can't do this any more",["You do not have to do this alone.","Call a helpline today (see More, Helplines).","Ask the GP for a care coordinator and respite care.","Put concrete tasks under Family and send a ready-made message."]]}};

/* ---------- volledige vertaling van de app met AI ---------- */
const FL={nl:['Nederlands','Dutch'],fr:['Français','French'],en:['English','English'],de:['Deutsch','German'],es:['Español','Spanish'],it:['Italiano','Italian'],pt:['Português','Portuguese'],pl:['Polski','Polish'],ro:['Română','Romanian'],el:['Ελληνικά','Greek'],tr:['Türkçe','Turkish'],ar:['العربية','Modern Standard Arabic'],ary:['الدارجة المغربية (Darija)','Moroccan Arabic (Darija), written in Arabic script'],ru:['Русский','Russian'],uk:['Українська','Ukrainian'],bg:['Български','Bulgarian'],hu:['Magyar','Hungarian'],cs:['Čeština','Czech'],sk:['Slovenčina','Slovak'],hr:['Hrvatski','Croatian'],sr:['Srpski','Serbian (Latin script)'],sq:['Shqip','Albanian'],sv:['Svenska','Swedish'],da:['Dansk','Danish'],no:['Norsk','Norwegian (Bokmål)'],fi:['Suomi','Finnish'],zh:['中文','Simplified Chinese'],ja:['日本語','Japanese'],ko:['한국어','Korean'],hi:['हिन्दी','Hindi'],ur:['اردو','Urdu'],fa:['فارسی','Persian'],id:['Bahasa Indonesia','Indonesian'],vi:['Tiếng Việt','Vietnamese'],th:['ไทย','Thai'],tl:['Tagalog','Tagalog (Filipino)'],sw:['Kiswahili','Swahili'],so:['Soomaali','Somali'],am:['አማርኛ','Amharic'],pap:['Papiamentu','Papiamentu'],ku:['Kurdî','Kurdish (Kurmanji, Latin script)']};
const RTL=['ar','ary','ur','fa'];
let SMP,smpTried=false,TRC={},TRL='',trBusy=false,trTimer=0,trRetry=0;const pend=new Set(),trFail=new Set();
const loadTR=l=>{if(TRL===l)return;TRL=l;try{TRC=JSON.parse(localStorage.getItem('vmn-tr-'+l)||'{}')}catch(e){TRC={}}};
const saveTR=()=>{try{localStorage.setItem('vmn-tr-'+TRL,JSON.stringify(TRC))}catch(e){}};
const trStatus=t=>{const e=$('trStatus');e.hidden=!t;e.textContent=t};
const skipEl=el=>!el||!!el.closest('script,style,svg,[data-notr]')||(!!UI[S.flang]&&!!el.closest('[data-i18n],nav'))||(!!SITX[S.flang]&&!!el.closest('#sits,#emerg,#sitIntro'));
const junk=s=>s.trim().length<2||/^[\d\s:.,·\-–+()\/%×◆●|]+$/.test(s);
const applyTR=nf=>{
// The standalone website has built-in translations, but no host translator.
// Skip repeated whole-document scans when there is no translation cache.
if (!window.claude) {
  if (S.flang === 'nl' && !TRL) return;
  if (S.flang !== 'nl') {
    loadTR(S.flang);
    if (!TRC || !Object.keys(TRC).length) return;
  }
}
const L=S.flang,restore=L==='nl';if(!restore)loadTR(L);
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while((n=w.nextNode())){if(n.__src===undefined){if(restore)continue;n.__src=n.nodeValue}const src=n.__src;
if(restore){if(n.nodeValue!==src)n.nodeValue=src;continue}
if(junk(src)||skipEl(n.parentElement))continue;const k=src.trim();const t=TRC[k];
if(t){const v=src.replace(k,t);if(n.nodeValue!==v)n.nodeValue=v}else if(!trFail.has(k))pend.add(k)}
document.querySelectorAll('[placeholder]').forEach(el=>{if(el.__ph===undefined)el.__ph=el.placeholder;const k=el.__ph.trim();if(restore||!k){el.placeholder=el.__ph;return}if(skipEl(el))return;if(TRC[k])el.placeholder=TRC[k];else if(!trFail.has(k))pend.add(k)});
if(!restore&&pend.size&&nf!==true)flushTR()};
const trPrompt=(b,l)=>`You translate a dementia care app for families and caregivers. Translate each string in the JSON array below into ${FL[l][1]}. Most strings are Dutch; if one is already in ${FL[l][1]}, return it unchanged. Rules: keep the meaning exact and medically accurate; use plain, warm, simple language that worried family members understand; keep personal names, medicine names, brand and organisation names, phone numbers, times, dates, URLs and numbers unchanged; keep leading symbols and punctuation; never add notes or explanations. Return only a JSON object {"t":[...]} with exactly ${b.length} strings in the same order.\n\n${JSON.stringify(b)}`;
async function flushTR(){if(trBusy)return;trBusy=true;
if(!smpTried){smpTried=true;try{SMP=await claude.use('sample')}catch(e){SMP=null}}
if(!SMP){trBusy=false;pend.forEach(k=>trFail.add(k));pend.clear();trStatus('Automatisch vertalen is hier niet beschikbaar; de inhoud blijft in het Nederlands.');return}
const lang=S.flang;
while(pend.size&&S.flang===lang){const batch=[...pend].slice(0,70);trStatus(FL[lang][0]+' … '+pend.size);
try{const res=await SMP.json(trPrompt(batch,lang),{modelTier:'default'});const arr=Array.isArray(res)?res:res&&res.t;
if(!Array.isArray(arr)||arr.length!==batch.length)throw{code:'bad'};
batch.forEach((s,i)=>{pend.delete(s);if(typeof arr[i]==='string'&&arr[i].trim())TRC[s]=arr[i];else trFail.add(s)});saveTR();trRetry=0;
applyTR(true)}
catch(e){const c=e&&e.code;if(c==='rate_limited'&&trRetry<3){trRetry++;trStatus('…');await new Promise(r=>setTimeout(r,20000));continue}
if(c==='not_granted'){pend.forEach(k=>trFail.add(k));pend.clear();trStatus('Vertalen is niet toegestaan; de inhoud blijft in het Nederlands.');trBusy=false;return}
batch.forEach(s=>{pend.delete(s);trFail.add(s)})}}
trBusy=false;if(S.flang===lang)trStatus('')}
new MutationObserver(()=>{clearTimeout(trTimer);trTimer=setTimeout(applyTR,150)}).observe(document.body,{childList:true,subtree:true});

/* ---------- hulpfuncties ---------- */
const stable=v=>Array.isArray(v)?v.map(stable):v&&typeof v==='object'?Object.keys(v).sort().reduce((o,k)=>(o[k]=stable(v[k]),o),{}):v;
const jstr=v=>JSON.stringify(stable(v===undefined?null:v));
const okImg=u=>typeof u==='string'&&/^data:image\/(png|jpe?g|webp|gif);base64,/.test(u);
const resizeImg=(file,max,q)=>new Promise((res,rej)=>{const r=new FileReader();r.onerror=rej;r.onload=()=>{const im=new Image();im.onerror=rej;im.onload=()=>{const c=document.createElement('canvas');const sc=Math.min(1,max/Math.max(im.width,im.height));c.width=Math.round(im.width*sc);c.height=Math.round(im.height*sc);c.getContext('2d').drawImage(im,0,0,c.width,c.height);res(c.toDataURL('image/jpeg',q))};im.src=r.result};r.readAsDataURL(file)});
const getSMP=async()=>{if(!smpTried){smpTried=true;try{SMP=await claude.use('sample')}catch(e){SMP=null}}return SMP};
const isEditing=()=>{const a=document.activeElement;return a&&/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)&&!!a.closest('main')};

/* ---------- gedeelde familie-omgeving ---------- */
const MAINK=['setup','type','ctry','home','plang','birth','mreg','name','carer','phone','people','program','meds','tasks','card','safe','prof','contacts','appts','plan','bag','patch'];
S.me=S.me||'';S.msgs=S.msgs||[];S.book=S.book||[];
let DB=null,UZ=null,DICT=null,mainExists=false,canWrite=true,lastMainF={},lastDays={},syncT=0,syncBusy=false,syncAgain=false,pendRender=false;
window.__shared=false;
const syncState=t=>{const e=$('syncState');if(e)e.textContent=t};
const normLog=l=>l?{a:l.a,f:l.f||[],n:l.n||'',by:l.by||''}:null;
const dayObj=d=>{const e=S.log.find(x=>x.d===d&&!x.s);return {d,log:normLog(e),med:S.mlog[d]||{},drink:S.drink[d]||0}};
function queueSync(){if(!window.__shared||!canWrite)return;clearTimeout(syncT);syncT=setTimeout(syncNow,700)}
window.__qs=queueSync;
async function syncNow(){if(!DB)return;if(syncBusy){syncAgain=true;return}syncBusy=true;
try{const ch={};MAINK.forEach(k=>{const j=jstr(S[k]);if(lastMainF[k]!==j)ch[k]=JSON.parse(j)});
if(Object.keys(ch).length){const ref=DB.doc('care/main');if(mainExists)await ref.update(ch);else{const all={};MAINK.forEach(k=>all[k]=JSON.parse(jstr(S[k])));await ref.set(all);mainExists=true}Object.keys(ch).forEach(k=>lastMainF[k]=jstr(ch[k]))}
const dates=new Set([...S.log.filter(x=>!x.s).map(x=>x.d),...Object.keys(S.mlog),...Object.keys(S.drink)]);
for(const d of dates){if(d<dayOff(60))continue;const o=dayObj(d);const j=jstr(o);if(lastDays[d]===j)continue;const ref=DB.doc('days/'+d);if(lastDays[d]!==undefined)await ref.update(JSON.parse(j));else await ref.set(JSON.parse(j));lastDays[d]=j}
syncState('Gedeeld met de familie. Laatst bijgewerkt om '+new Date().toLocaleTimeString('nl-BE',{hour:'2-digit',minute:'2-digit'})+'.')}
catch(e){const c=e&&e.code;if(c==='invalid_argument'){canWrite=false;syncState('Je kunt meekijken, maar niets wijzigen. Vraag de eigenaar om je toegang als "bijdrager" te geven.')}else if(c==='quota_exceeded')syncState('De gedeelde opslag is vol. Verwijder oude foto\'s uit het levensboek.');else{syncState('Synchroniseren lukte even niet. We proberen het zo opnieuw.');setTimeout(queueSync,15000)}}
syncBusy=false;if(syncAgain){syncAgain=false;syncNow()}}
const applyMain=data=>{let ch=false;MAINK.forEach(k=>{if(!(k in data))return;const j=jstr(data[k]);lastMainF[k]=j;if(jstr(S[k])!==j){S[k]=data[k]===null?JSON.parse(jstr(def[k])):JSON.parse(j);ch=true}});return ch};
const applyDays=snap=>{let ch=false;snap.docs.forEach(doc=>{const o=doc.data();if(!o||typeof o.d!=='string')return;const d=o.d;const rem={d,log:normLog(o.log),med:o.med||{},drink:o.drink||0};const j=jstr(rem);lastDays[d]=j;if(jstr(dayObj(d))===j)return;ch=true;
S.log=S.log.filter(x=>x.d!==d);if(rem.log)S.log.push(Object.assign({d},JSON.parse(jstr(rem.log))));S.mlog[d]=JSON.parse(jstr(rem.med));S.drink[d]=rem.drink});return ch};
const refresh=()=>{saveLocal();if(isEditing()){pendRender=true;return}renderAll()};
document.addEventListener('focusout',()=>setTimeout(()=>{if(pendRender&&!isEditing()){pendRender=false;renderAll()}},50));
const listOf=s=>s.docs.map(d=>Object.assign({id:d.id},JSON.parse(JSON.stringify(d.data()||{}))));
const startShared=()=>{window.__shared=true;
const t=setTimeout(()=>syncState('De gedeelde gegevens zijn nog niet bereikbaar; wat je ziet kan verouderd zijn.'),10000);
DB.doc('care/main').onSnapshot(s=>{if(!s.metadata.fromCache)clearTimeout(t);if(s.exists){mainExists=true;if(applyMain(s.data()))refresh()}},()=>{clearTimeout(t);syncState('De gedeelde gegevens zijn niet bereikbaar.')});
DB.collection('days').where('d','>=',dayOff(30)).onSnapshot(s=>{if(applyDays(s))refresh()},()=>{});
DB.collection('msgs').orderBy('at','desc').limit(20).onSnapshot(s=>{S.msgs=listOf(s);renderMsgs();renderMsgAdmin()},()=>{});
DB.collection('book').orderBy('at','desc').limit(200).onSnapshot(s=>{S.book=listOf(s);renderBook();renderBookAdmin()},()=>{});
syncState('Gedeeld met de familie.');$('joinBtn').hidden=true};
(async()=>{try{DB=await claude.use('db')}catch(e){DB=null}
try{DICT=await claude.use('dictation')}catch(e){DICT=null}
if(DICT){$('aiMic').hidden=false;$('askBtn').hidden=false;setupDict()}
if(!DB){syncState('Alleen op dit toestel. Delen met de familie werkt zodra de app gedeeld is en je bent aangemeld.');return}
try{UZ=await claude.use('user');const w=UZ&&await UZ.can('data.write');if(w===false)canWrite=false}catch(e){}
const t=setTimeout(()=>syncState('De gedeelde gegevens zijn nog niet bereikbaar.'),10000);let snap;
try{snap=await DB.doc('care/main').get()}catch(e){clearTimeout(t);syncState('De gedeelde gegevens zijn niet bereikbaar.');return}
clearTimeout(t);
if(snap.exists){mainExists=true;applyMain(snap.data());S.setup=true;saveLocal();renderAll();startShared();toast('Gegevens van de familie geladen')}
else{$('joinBtn').hidden=!canWrite;syncState(canWrite?'Nog niet gedeeld. Start de gedeelde omgeving; daarna ziet iedereen met toegang dezelfde gegevens.':'De familie heeft nog niets gedeeld.')}})();
$('joinBtn').onclick=async()=>{if(!DB||!canWrite)return;$('joinBtn').disabled=true;window.__shared=true;
try{await syncNow();for(const m of S.msgs.filter(x=>x.local)){const o=Object.assign({},m);delete o.id;delete o.local;await DB.collection('msgs').add(o)}
for(const b of S.book.filter(x=>x.local)){const o=Object.assign({},b);delete o.id;delete o.local;await DB.collection('book').add(o)}
startShared();toast('De gedeelde familie-omgeving staat klaar')}catch(e){window.__shared=false;$('joinBtn').disabled=false;toast('Starten lukte niet. Probeer het opnieuw.')}};
$('meName').value=S.me;$('meName').onchange=()=>{S.me=$('meName').value.trim();if(!S.giver)S.giver=S.me;saveLocal()};

/* ---------- vertalen van familieteksten naar de taal van de patiënt ---------- */
const trCache={};
const trFor=async(item,coll,src)=>{const pl=S.plang;if(!src)return src;if((item.lang||'nl')===pl)return src;if(item.tr&&typeof item.tr[pl]==='string')return item.tr[pl];
const key=pl+'|'+src;if(trCache[key])return trCache[key];const smp=await getSMP();if(!smp)return src;
try{const r=await smp(`Translate this short text, written by a family member for an older person living with dementia, into ${FL[pl][1]}. Keep it warm and simple and keep the same meaning. Keep names unchanged. Reply with only the translation.\n\n${src}`,{modelTier:'quick'});const out=(r&&r.text||'').trim();
if(out){trCache[key]=out;if(window.__shared&&canWrite&&item.id&&!item.local)DB.doc(coll+'/'+item.id).update({tr:{[pl]:out}}).catch(()=>{});return out}}catch(e){}return src};

/* ---------- berichten van de familie ---------- */
const renderMsgs=()=>{const box=$('msgsBox');const ms=S.msgs.slice(0,3);box.hidden=!ms.length;if(!ms.length){box.innerHTML='';return}
box.innerHTML=`<h3>${esc(tx('msgs'))}</h3>`+ms.map((m,i)=>`<div class="msg" style="align-items:flex-start">${okImg(m.photo)?`<img src="${m.photo}" alt="" style="width:120px;height:120px;object-fit:cover;border-radius:14px;flex:none">`:''}<span><b>${esc(m.by||'')}</b><br><span id="mt${i}" style="font-size:21px">${esc(m.text||'')}</span></span></div>`).join('');
ms.forEach(async(m,i)=>{const t=await trFor(m,'msgs',m.text);const el=$('mt'+i);if(el&&t)el.textContent=t})};
const renderMsgAdmin=()=>{$('msgList').innerHTML=S.msgs.slice(0,10).map(m=>`<li><span><b>${esc(m.by||'')}</b> · ${esc(m.text||'')}</span><button class="x" data-dmsg="${esc(m.id)}" aria-label="Verwijder">×</button></li>`).join('')||'<li class="mut">Nog geen berichten.</li>'};
let msgPhoto='';
$('msgPhoto').onchange=async()=>{const f=$('msgPhoto').files[0];if(!f)return;try{msgPhoto=await resizeImg(f,500,.7);$('msgPrev').innerHTML=`<img src="${msgPhoto}" alt="" style="width:80px;height:80px;object-fit:cover;border-radius:12px">`}catch(e){toast('Foto laden lukte niet')}};
$('msgSend').onclick=async()=>{const text=$('msgText').value.trim();if(!text&&!msgPhoto){toast('Schrijf een bericht of kies een foto');return}
const m={text,photo:msgPhoto,by:S.me||'Familie',at:Date.now(),lang:S.flang,tr:{}};
if(window.__shared&&canWrite){try{await DB.collection('msgs').add(m);DB.collection('msgs').where('at','<',Date.now()-60*864e5).limit(20).get().then(s=>s.docs.forEach(d=>DB.doc('msgs/'+d.id).delete().catch(()=>{}))).catch(()=>{})}catch(e){toast('Versturen lukte niet');return}}
else{S.msgs.unshift(Object.assign({id:'l'+Date.now(),local:true},m));S.msgs=S.msgs.slice(0,20);save();renderMsgs();renderMsgAdmin()}
$('msgText').value='';msgPhoto='';$('msgPrev').innerHTML='';$('msgPhoto').value='';toast('Bericht verstuurd naar het scherm Vandaag')};

/* ---------- levensboek ---------- */
let bookPhoto='';
const renderBook=()=>{const B=S.book;$('bookTitle').textContent=tx('book');$('bkRead').textContent=tx('read');
$('bookTrack').innerHTML=B.length?B.map((b,i)=>`<figure class="slide">${okImg(b.photo)?`<img src="${b.photo}" alt="">`:''}<figcaption><span id="bc${i}" style="font-size:24px;font-weight:700">${esc(b.cap||'')}</span>${b.when?`<br><span style="font-size:19px;opacity:.85">${esc(b.when)}</span>`:''}</figcaption></figure>`).join(''):'<p class="mut" style="padding:20px">Nog geen herinneringen. De familie voegt ze toe bij Familie.</p>';
B.forEach(async(b,i)=>{const t=await trFor(b,'book',b.cap);const el=$('bc'+i);if(el&&t)el.textContent=t})};
const renderBookAdmin=()=>{$('bookList').innerHTML=S.book.slice(0,30).map(b=>`<li>${okImg(b.photo)?`<img src="${b.photo}" alt="" style="width:48px;height:48px;object-fit:cover;border-radius:8px">`:''}<span>${esc(b.cap||'')} <span class="mut">${esc(b.when||'')}</span></span><button class="x" data-dbook="${esc(b.id)}" aria-label="Verwijder">×</button></li>`).join('')||'<li class="mut">Nog geen foto\'s.</li>'};
$('bookFile').onchange=async()=>{const f=$('bookFile').files[0];if(!f)return;try{bookPhoto=await resizeImg(f,700,.72);$('bookPrev').innerHTML=`<img src="${bookPhoto}" alt="" style="width:100px;height:100px;object-fit:cover;border-radius:12px">`}catch(e){toast('Foto laden lukte niet')}};
$('bookAdd').onclick=async()=>{if(!bookPhoto){toast('Kies eerst een foto');return}const o={photo:bookPhoto,cap:$('bookCap').value.trim(),when:$('bookWhen').value.trim(),by:S.me||'',at:Date.now(),lang:S.flang,tr:{}};
if(window.__shared&&canWrite){try{await DB.collection('book').add(o)}catch(e){toast(e&&e.code==='quota_exceeded'?'De opslag is vol':'Opslaan lukte niet');return}}
else{if(S.book.length>=30){toast('Op dit toestel passen maximaal 30 foto\'s. Deel de app met de familie voor meer.');return}S.book.unshift(Object.assign({id:'l'+Date.now(),local:true},o));save();renderBook();renderBookAdmin()}
bookPhoto='';['bookCap','bookWhen'].forEach(i=>$(i).value='');$('bookPrev').innerHTML='';$('bookFile').value='';toast('Herinnering toegevoegd')};
document.addEventListener('click',e=>{const d=e.target.dataset;
if(d.dmsg){if(window.__shared&&canWrite)DB.doc('msgs/'+d.dmsg).delete().catch(()=>toast('Verwijderen lukte niet'));else{S.msgs=S.msgs.filter(m=>m.id!==d.dmsg);save();renderMsgs();renderMsgAdmin()}}
if(d.dbook){if(window.__shared&&canWrite)DB.doc('book/'+d.dbook).delete().catch(()=>toast('Verwijderen lukte niet'));else{S.book=S.book.filter(b=>b.id!==d.dbook);save();renderBook();renderBookAdmin()}}});
const slideBy=n=>{const tr=$('bookTrack');tr.scrollBy({left:n*tr.clientWidth,behavior:'smooth'})};
$('bkPrev').onclick=()=>slideBy(-1);$('bkNext').onclick=()=>slideBy(1);
$('bookTrack').addEventListener('keydown',e=>{if(e.key==='ArrowRight')slideBy(1);if(e.key==='ArrowLeft')slideBy(-1)});
$('bkRead').onclick=()=>{const tr=$('bookTrack');const i=Math.round(tr.scrollLeft/Math.max(1,tr.clientWidth));const el=$('bc'+i);if(el)speak(el.textContent)};

/* ---------- AI-hulp (Wat nu?) ---------- */
let aiConv=[],aiBusy=false;
const aiCtx=()=>{const t=T[S.type];const L=S.log.filter(e=>!e.s).sort((a,b)=>b.d.localeCompare(a.d)).slice(0,10);
return `Patient: ${S.name}, ${t.n}. Lives ${S.home==='huis'?'in a care home':'at home'}. Country: ${C[S.ctry][0]}; emergency number ${C[S.ctry][1]}.
Important warning: ${t.card}
Medicines: ${S.meds.map(m=>`${m.n} ${m.dose} at ${m.times.join('/')}`).join('; ')||'none listed'}.
Recent diary (newest first; alertness 1 = very drowsy, 5 = clear): ${L.map(e=>`${e.d}: ${e.a}${e.f.length?' ['+e.f.map(flagName).join(', ')+']':''}${e.n?' "'+e.n+'"':''}`).join(' | ')||'nothing recorded yet'}.
Today is ${today()}.`};
const aiRules=()=>`You are a calm, warm and practical dementia care advisor inside a family care app. Answer in ${FL[S.flang][1]}, in plain language a worried family member understands.
Work in this order (the DICE approach): 1. Safety first: if anything suggests an emergency (unconscious, trouble breathing, signs of stroke, a serious fall or head injury, sudden severe confusion with fever, danger to self or others), say first and clearly to call ${C[S.ctry][1]} now. 2. Understand: name what is probably happening; ask at most one short question only if it really matters. 3. Possible causes to check: pain, infection, constipation, too little to drink, medicines, sleep, hearing or sight, the surroundings, boredom, fear or unmet needs. 4. What to do now: concrete, non-drug steps. 5. When to call the doctor.
Never give medicine doses and never tell them to start, stop or change a medicine: refer to the doctor or pharmacist. For Lewy body or Parkinson dementia, remember the antipsychotic sensitivity. Be kind to the caregiver too. Keep it under 220 words. No headings or markdown; use short lines starting with "• ".`;
const aiRender=()=>{const out=$('aiOut');out.innerHTML='';aiConv.forEach((m,i)=>{if(i===0&&m.role==='user'){const p=document.createElement('p');p.className='mut';p.textContent=m.q;out.appendChild(p);return}const p=document.createElement('p');p.style.cssText=m.role==='user'?'color:var(--mut)':'background:var(--bg);border-radius:12px;padding:12px';p.textContent=m.role==='user'?m.content:m.content;p.id=i===aiConv.length-1?'aiLast':'';out.appendChild(p)})};
$('aiAsk').onclick=async()=>{const q=$('aiQ').value.trim();if(!q||aiBusy)return;const smp=await getSMP();if(!smp){toast('De AI-hulp is hier niet beschikbaar');return}aiBusy=true;$('aiAsk').disabled=true;
aiConv.push(aiConv.length?{role:'user',content:q}:{role:'user',content:aiRules()+'\n\n'+aiCtx()+'\n\nThe family member says: '+q,q});aiConv.push({role:'assistant',content:'…'});aiRender();$('aiQ').value='';
try{const r=await smp(aiConv.slice(0,-1).map(m=>({role:m.role,content:m.content})),{modelTier:'default',cache:false,onText:({text})=>{aiConv[aiConv.length-1].content=text;const el=$('aiLast');if(el)el.textContent=text}});aiConv[aiConv.length-1].content=(r&&r.text)||aiConv[aiConv.length-1].content}
catch(e){aiConv.pop();aiConv.pop();toast(e&&e.code==='rate_limited'?'Even geduld, probeer het zo opnieuw':'De AI-hulp gaf geen antwoord')}
aiBusy=false;$('aiAsk').disabled=false;$('aiNew').hidden=!aiConv.length;aiRender()};
$('aiNew').onclick=()=>{aiConv=[];aiRender();$('aiNew').hidden=true};

/* ---------- AI-samenvatting voor de arts ---------- */
$('aiSum').onclick=async()=>{const smp=await getSMP();if(!smp){toast('De AI-hulp is hier niet beschikbaar');return}$('aiSum').disabled=true;$('sumOut').textContent='…';
const L=S.log.filter(e=>!e.s).sort((a,b)=>a.d.localeCompare(b.d)).slice(-30);
const adh=Array.from({length:14},(_,i)=>dayOff(i)).map(d=>{const l=S.mlog[d]||{};const v=Object.values(l).filter(Boolean);return v.length?`${d}: ${v.filter(x=>x.s==='given').length} given, ${v.filter(x=>x.s==='refused').length} refused, ${v.filter(x=>x.s==='skip').length} skipped`:''}).filter(Boolean);
const prompt=`Write a short, factual summary for a doctor visit, in ${FL[S.flang][1]}, from a family's care diary. Patient: ${S.name}, ${T[S.type].n}. Medicines: ${S.meds.map(m=>`${m.n} ${m.dose} ${m.times.join('/')}`).join('; ')||'none listed'}.
Diary (alertness 1 = very drowsy, 5 = clear): ${L.map(e=>`${e.d}: ${e.a}${e.f.length?' ['+e.f.map(flagName).join(', ')+']':''}${e.n?' "'+e.n+'"':''}`).join(' | ')||'none'}.
Medication record: ${adh.join(' | ')||'not recorded'}.
Structure: overall trend; notable symptoms with how often and when; possible triggers or patterns; medication taken, refused or skipped; 3 to 5 questions the family can ask the doctor. Do not diagnose and do not advise treatment. Plain text, short lines, under 250 words.`;
try{const r=await smp(prompt,{modelTier:'default',cache:false,onText:({text})=>{$('sumOut').textContent=text}});$('sumOut').textContent=(r&&r.text)||$('sumOut').textContent;$('sumCopy').hidden=false}catch(e){$('sumOut').textContent='';toast('De samenvatting lukte niet')}
$('aiSum').disabled=false};
$('sumCopy').onclick=()=>copyText($('sumOut').textContent,'Samenvatting gekopieerd');

/* ---------- spraak: de patiënt stelt een vraag ---------- */
let dictTarget='',pq='',listening=false;
function setupDict(){DICT.onPartial(({text})=>{if(dictTarget==='patient')$('askOut').textContent=pq+' '+text;else if(dictTarget==='ai')$('aiQ').placeholder=text});
DICT.onFinal(({text})=>{if(dictTarget==='patient'){pq=(pq+' '+text).trim();$('askOut').textContent=pq}else if(dictTarget==='ai'){$('aiQ').value=($('aiQ').value+' '+text).trim()}});
DICT.onState(({state})=>{listening=state==='listening';if(dictTarget==='patient'){$('askBtn').textContent=listening?tx('listen'):tx('ask');if(!listening&&pq.trim()){const q=pq;pq='';answerPatient(q)}}if(dictTarget==='ai')$('aiMic').textContent=listening?'Stop':'Spreek in'})}
$('askBtn').onclick=()=>{if(!DICT)return;if(listening){DICT.stop().catch(()=>{});return}dictTarget='patient';pq='';$('askOut').hidden=false;$('askOut').textContent=tx('listen');DICT.start().catch(()=>{$('askBtn').hidden=true})};
$('aiMic').onclick=()=>{if(!DICT)return;if(listening){DICT.stop().catch(()=>{});return}dictTarget='ai';DICT.start().catch(()=>{$('aiMic').hidden=true})};
const answerPatient=async q=>{const smp=await getSMP();if(!smp)return;const d=new Date();const L=P();
const items=[...S.program,...(S.appts||[]).filter(a=>a.d===today())].sort((a,b)=>(a.t||'').localeCompare(b.t||'')).map(i=>`${i.t||''} ${i.w}`).join('; ');
const prompt=`You are a gentle helper on the home screen of ${S.name}, a person living with dementia. Answer their spoken question in ${FL[S.plang][1]}, in at most two short, warm, simple sentences, speaking directly to them.
Facts you may use: now it is ${d.toLocaleDateString(L[1],{weekday:'long',day:'numeric',month:'long',year:'numeric'})}, ${d.toLocaleTimeString(L[1],{hour:'2-digit',minute:'2-digit'})}, ${L[2][partIdx(d.getHours())]}. Today's plan: ${items||'nothing special'}. People: ${S.people.map(p=>p.n+' ('+p.r+')').join(', ')}. The main contact is ${S.carer}.
Rules: use only these facts and never invent anything. If the question is about someone or something not listed, or about a person who may have died, do not give news; reassure kindly and suggest calling ${S.carer} with the big button. If they mention pain, a fall, feeling unwell or fear, reassure them and tell them to press the button to call ${S.carer}.
Their question: "${q}"`;
try{const r=await smp(prompt,{modelTier:'quick'});const a=(r&&r.text||'').trim();if(a){$('askOut').textContent=a;speak(a)}}catch(e){$('askOut').textContent=''}};

/* ---------- tip van de dag ---------- */
const renderTip=()=>{const all=GUIDE.flatMap(g=>g[3].map(t=>[g[1],t]));const n=Math.floor(Date.now()/864e5)%all.length;$('tip').innerHTML=`<b>Tip van vandaag</b> <span class="mut">· ${esc(all[n][0])}</span><br>${esc(all[n][1])}`};

const setupLabels = ['sType','sCtry','sFLang','sLang','sHome','fName','fBirth','fCarer','fPhone','fPeople'];
const setupTranslations = {
  nl: {
    welcome:'Welkom. Kies de vorm van dementie en het land. Dit past tips, hulplijnen, de alarmkaart en muziek aan.',
    start:'Nu instellen', saved:'Opgeslagen. De app is aangepast.'
  },
  en: {
    intro:'Dementia care for people and their families',
    welcome:'Welcome. Choose the type of dementia and country to tailor tips, helplines, the emergency card and music. Some content is available only in Dutch.',
    start:'Set up now', save:'Save', saved:'Settings saved.',
    labels:['Type of dementia','Country','Family language','Language for Today, the calm screen and read-aloud','Where does your loved one live?','Name','Year of birth','Primary contact','Contact phone','People (one per line: name, relationship)'],
    homes:['At home','In a care home'],other:'Other country',
    types:['Alzheimer’s disease','Vascular dementia','Lewy body dementia','Parkinson’s disease dementia','Frontotemporal dementia (FTD)','Mixed or unknown']
  },
  fr: {
    intro:'Accompagner les personnes atteintes de démence et leurs familles',
    welcome:'Bienvenue. Choisissez le type de démence et le pays pour adapter les conseils, les lignes d’aide, la carte d’urgence et la musique. Certains contenus sont uniquement en néerlandais.',
    start:'Configurer maintenant', save:'Enregistrer', saved:'Paramètres enregistrés.',
    labels:['Type de démence','Pays','Langue de la famille','Langue pour Aujourd’hui, l’écran apaisant et la lecture à voix haute','Où vit votre proche ?','Nom','Année de naissance','Contact principal','Téléphone du contact','Entourage (une personne par ligne : nom, lien)'],
    homes:['À domicile','En établissement de soins'],other:'Autre pays',
    types:['Maladie d’Alzheimer','Démence vasculaire','Démence à corps de Lewy','Démence associée à la maladie de Parkinson','Démence frontotemporale (DFT)','Mixte ou inconnue']
  },
  ar: {
    intro:'رعاية المصابين بالخرف ودعم أسرهم',
    welcome:'مرحبًا. اختر نوع الخرف والبلد لتخصيص النصائح وخطوط المساعدة وبطاقة الطوارئ والموسيقى. بعض المحتوى متاح باللغة الهولندية فقط.',
    start:'بدء الإعداد', save:'حفظ', saved:'تم حفظ الإعدادات.',
    labels:['نوع الخرف','البلد','لغة الأسرة','لغة شاشة اليوم وشاشة التهدئة والقراءة بصوت عالٍ','أين يعيش قريبك؟','الاسم','سنة الميلاد','جهة الاتصال الرئيسية','رقم الهاتف','الأقارب (شخص في كل سطر: الاسم، صلة القرابة)'],
    homes:['في المنزل','في دار رعاية'],other:'بلد آخر',
    types:['مرض ألزهايمر','الخرف الوعائي','خرف أجسام ليوي','الخرف المرتبط بمرض باركنسون','الخرف الجبهي الصدغي','مختلط أو غير معروف']
  }
};
const setupText = () => setupTranslations[S.flang] || setupTranslations.nl;
const originalText = new WeakMap();
function localLabel(node, text) {
  if (!originalText.has(node)) originalText.set(node,node.textContent);
  node.textContent = text || originalText.get(node);
}
function applySetupLanguage() {
  const t = setupText();
  const notices = {
    en:'Some text is automatically translated. Ask a doctor or pharmacist if you are unsure about medical information.',
    fr:'Certains textes sont traduits automatiquement. En cas de doute sur une information médicale, consultez un médecin ou un pharmacien.',
    ar:'تُرجمت بعض النصوص آليًا. إذا كانت لديك شكوك بشأن المعلومات الطبية، فاستشر طبيبًا أو صيدليًا.'
  };
  localLabel($('aiNote'),notices[S.flang]);
  const banner = $('setupBanner');
  banner.lang = S.flang || 'nl';
  banner.dir = RTL.includes(S.flang) ? 'rtl' : 'ltr';
  $('setupCopy').textContent = t.welcome;
  $('startSetup').textContent = t.start;
  localLabel($('familyIntro'),t.intro);
  localLabel($('saveInfo'),t.save);
  localLabel(document.querySelector('#v-instellen > p'), t.labels && t.welcome);
  setupLabels.forEach((key,i)=>localLabel(document.querySelector('label[for="'+key+'"]'),t.labels?.[i]));
  Array.from($('sHome').options).forEach((option,i)=>localLabel(option,t.homes?.[i]));
  const types = ['alz','vas','lbd','pdd','ftd','mix'];
  const typeName = key => t.types?.[types.indexOf(key)] || T[key].n;
  let regions;
  if(t.labels && typeof Intl.DisplayNames === 'function') regions = new Intl.DisplayNames([S.flang],{type:'region'});
  const country = key => key==='xx' ? t.other || C[key][0] :
    (regions && /^[a-z]{2}$/.test(key) && regions.of(key.toUpperCase())) || C[key][0];
  for(const option of $('sType').options) option.textContent = typeName(option.value);
  for(const option of $('sCtry').options) option.textContent = country(option.value);
  $('chip').textContent = typeName(S.type)+' · '+country(S.ctry);
}

const renderAll=()=>{renderToday();renderLog();renderSit();renderFam();renderMore();
if(location.hash==='#gids') renderGuide();
else $('gids').replaceChildren();
renderMeds();renderExtras();renderMsgs();renderMsgAdmin();renderBook();renderBookAdmin();renderTip();applyUI()};
renderAll();route();
}
