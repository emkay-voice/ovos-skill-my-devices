"""The skill's sentences in every language Emkay ships, in one place to
review and correct. Writes locale/<lang>/ (intents, dialogs, skill.json).
Run from the repository root:

    python tools/languages.py
"""
import json
from pathlib import Path

L = {}
L["en-US"] = {
 "name": "My devices",
 "description": "Ask the assistant about the other devices it shares with: sync now, when it last did, and which devices it is together with.",
 "sync_now.intent": ["sync (now|with my other devices|with the others)", "get (the news|what is new) from my (other |)devices", "(update|catch up) with my other devices"],
 "last_sync.intent": ["when did you last sync", "are you in step with (the others|my other devices)", "when did you last hear from my other devices"],
 "devices.intent": ["which devices are you (together|sharing) with", "(which|how many) devices do (I|we) have", "who are you together with"],
 "syncing.dialog": ["I'll get the news from your other devices.", "Let me catch up with the others."],
 "synced.dialog": ["Done. I'm in step with {others}.", "All caught up with {others}."],
 "offline.dialog": ["I can't reach your other devices right now. I'll keep trying.", "The others are out of reach at the moment, but I'll catch up later."],
 "last_sync.dialog": ["I was last in step with the others {when}.", "I last heard from your other devices {when}."],
 "not_yet.dialog": ["I haven't been in step with the others yet."],
 "devices.dialog": ["I'm together with {names}.", "We are {count} more: {names}."],
 "devices_none.dialog": ["No other devices have joined yet."],
 "alone.dialog": ["I'm not sharing with other devices yet. You can set it up in the control panel, under My devices."],
 "no_plugin.dialog": ["I can't share with other devices here: the sync plugin is not installed."],
 "and.dialog": ["and"],
 "ago_now.dialog": ["just now"],
 "ago_minutes.dialog": ["{n} minutes ago"],
 "ago_hours.dialog": ["{n} hours ago"],
 "examples": ["Sync with my other devices", "When did you last sync?", "Which devices are you together with?"],
}
L["da-DK"] = {
 "name": "Mine enheder",
 "description": "Spørg assistenten om de andre enheder, den deler med: synk nu, hvornår den sidst gjorde det, og hvilke enheder den er sammen med.",
 "sync_now.intent": ["(synkroniser|synk) (nu|med mine andre enheder|med de andre)", "hent (nyt|det nye) fra mine (andre |)enheder", "(opdater|kom i takt) med mine andre enheder"],
 "last_sync.intent": ["hvornår har du sidst synkroniseret", "er du i takt med (de andre|mine andre enheder)", "hvornår har du sidst hørt fra mine andre enheder"],
 "devices.intent": ["hvilke enheder (er du sammen med|deler du med)", "(hvilke|hvor mange) enheder har (jeg|vi)", "hvem er du sammen med"],
 "syncing.dialog": ["Jeg henter nyt fra dine andre enheder.", "Lad mig lige komme i takt med de andre."],
 "synced.dialog": ["Så er jeg i takt med {others}.", "Færdig. Nu er jeg i takt med {others}."],
 "offline.dialog": ["Jeg kan ikke nå dine andre enheder lige nu. Jeg prøver igen.", "De andre er uden for rækkevidde lige nu, men jeg indhenter det senere."],
 "last_sync.dialog": ["Jeg var sidst i takt med de andre {when}.", "Jeg hørte sidst fra dine andre enheder {when}."],
 "not_yet.dialog": ["Jeg har ikke været i takt med de andre endnu."],
 "devices.dialog": ["Jeg er sammen med {names}.", "Vi er {count} andre: {names}."],
 "devices_none.dialog": ["Der er ikke kommet andre enheder med endnu."],
 "alone.dialog": ["Jeg deler ikke med andre enheder endnu. Det kan du sætte op i kontrolpanelet under Mine enheder."],
 "no_plugin.dialog": ["Jeg kan ikke dele med andre enheder her: synk-pluginet er ikke installeret."],
 "and.dialog": ["og"],
 "ago_now.dialog": ["lige nu"],
 "ago_minutes.dialog": ["for {n} minutter siden"],
 "ago_hours.dialog": ["for {n} timer siden"],
 "examples": ["Synkroniser med mine andre enheder", "Hvornår har du sidst synkroniseret?", "Hvilke enheder er du sammen med?"],
}
L["de-DE"] = {
 "name": "Meine Geräte",
 "description": "Frag den Assistenten nach den anderen Geräten, mit denen er teilt: jetzt abgleichen, wann zuletzt, und mit welchen Geräten er zusammen ist.",
 "sync_now.intent": ["(gleich|gleiche) (dich |)(jetzt|mit meinen anderen Geräten|mit den anderen) ab", "synchronisiere (dich |)(jetzt|mit meinen anderen Geräten|mit den anderen)", "hol (das Neue|die Neuigkeiten) von meinen (anderen |)Geräten"],
 "last_sync.intent": ["wann hast du zuletzt abgeglichen", "bist du (auf dem gleichen Stand|abgeglichen) mit (den anderen|meinen anderen Geräten)", "wann hast du zuletzt von meinen anderen Geräten gehört"],
 "devices.intent": ["mit welchen Geräten (bist du zusammen|teilst du)", "(welche|wie viele) Geräte (habe ich|haben wir)", "mit wem bist du zusammen"],
 "syncing.dialog": ["Ich hole das Neue von deinen anderen Geräten.", "Einen Moment, ich gleiche mich mit den anderen ab."],
 "synced.dialog": ["Fertig. Ich bin auf dem gleichen Stand wie {others}.", "Alles abgeglichen mit {others}."],
 "offline.dialog": ["Ich erreiche deine anderen Geräte gerade nicht. Ich versuche es weiter.", "Die anderen sind gerade nicht erreichbar, aber ich hole es später nach."],
 "last_sync.dialog": ["Ich war zuletzt {when} mit den anderen abgeglichen.", "Ich habe zuletzt {when} von deinen anderen Geräten gehört."],
 "not_yet.dialog": ["Ich war noch nicht mit den anderen abgeglichen."],
 "devices.dialog": ["Ich bin zusammen mit {names}.", "Wir sind {count} weitere: {names}."],
 "devices_none.dialog": ["Es sind noch keine anderen Geräte dazugekommen."],
 "alone.dialog": ["Ich teile noch mit keinen anderen Geräten. Das kannst du in der Systemsteuerung unter Meine Geräte einrichten."],
 "no_plugin.dialog": ["Ich kann hier nicht mit anderen Geräten teilen: das Sync-Plugin ist nicht installiert."],
 "and.dialog": ["und"],
 "ago_now.dialog": ["gerade eben"],
 "ago_minutes.dialog": ["vor {n} Minuten"],
 "ago_hours.dialog": ["vor {n} Stunden"],
 "examples": ["Gleich mit meinen anderen Geräten ab", "Wann hast du zuletzt abgeglichen?", "Mit welchen Geräten bist du zusammen?"],
}
L["fr-FR"] = {
 "name": "Mes appareils",
 "description": "Demande à l'assistant des nouvelles des autres appareils avec lesquels il partage : synchroniser maintenant, quand il l'a fait la dernière fois, et avec quels appareils il est.",
 "sync_now.intent": ["synchronise(-toi|) (maintenant|avec mes autres appareils|avec les autres)", "récupère les nouvelles de mes (autres |)appareils", "mets-toi à jour avec mes autres appareils"],
 "last_sync.intent": ["quand t'es-tu synchronisé pour la dernière fois", "es-tu à jour avec (les autres|mes autres appareils)", "quand as-tu eu des nouvelles de mes autres appareils"],
 "devices.intent": ["avec quels appareils (es-tu|partages-tu)", "(quels|combien d') appareils (ai-je|avons-nous)", "avec qui es-tu"],
 "syncing.dialog": ["Je récupère les nouvelles de tes autres appareils.", "Un instant, je me mets à jour avec les autres."],
 "synced.dialog": ["C'est fait. Je suis à jour avec {others}.", "Tout est à jour avec {others}."],
 "offline.dialog": ["Je n'arrive pas à joindre tes autres appareils pour l'instant. Je réessaierai.", "Les autres sont hors de portée pour le moment, mais je rattraperai plus tard."],
 "last_sync.dialog": ["J'étais à jour avec les autres {when}.", "J'ai eu des nouvelles de tes autres appareils {when}."],
 "not_yet.dialog": ["Je ne me suis pas encore synchronisé avec les autres."],
 "devices.dialog": ["Je suis avec {names}.", "Nous sommes {count} de plus : {names}."],
 "devices_none.dialog": ["Aucun autre appareil ne nous a encore rejoints."],
 "alone.dialog": ["Je ne partage encore avec aucun autre appareil. Tu peux le configurer dans le panneau de contrôle, sous Mes appareils."],
 "no_plugin.dialog": ["Je ne peux pas partager avec d'autres appareils ici : le plugin de synchronisation n'est pas installé."],
 "and.dialog": ["et"],
 "ago_now.dialog": ["à l'instant"],
 "ago_minutes.dialog": ["il y a {n} minutes"],
 "ago_hours.dialog": ["il y a {n} heures"],
 "examples": ["Synchronise-toi avec mes autres appareils", "Quand t'es-tu synchronisé pour la dernière fois ?", "Avec quels appareils es-tu ?"],
}
L["es-ES"] = {
 "name": "Mis dispositivos",
 "description": "Pregunta al asistente por los otros dispositivos con los que comparte: sincronizar ahora, cuándo lo hizo por última vez y con qué dispositivos está.",
 "sync_now.intent": ["sincroniza(te|) (ahora|con mis otros dispositivos|con los demás)", "trae las novedades de mis (otros |)dispositivos", "ponte al día con mis otros dispositivos"],
 "last_sync.intent": ["cuándo te sincronizaste por última vez", "estás al día con (los demás|mis otros dispositivos)", "cuándo supiste de mis otros dispositivos por última vez"],
 "devices.intent": ["con qué dispositivos (estás|compartes)", "(qué|cuántos) dispositivos (tengo|tenemos)", "con quién estás"],
 "syncing.dialog": ["Voy a traer las novedades de tus otros dispositivos.", "Un momento, me pongo al día con los demás."],
 "synced.dialog": ["Listo. Estoy al día con {others}.", "Todo al día con {others}."],
 "offline.dialog": ["Ahora no llego a tus otros dispositivos. Lo seguiré intentando.", "Los demás están fuera de alcance ahora, pero me pondré al día más tarde."],
 "last_sync.dialog": ["Estuve al día con los demás {when}.", "Supe de tus otros dispositivos {when}."],
 "not_yet.dialog": ["Aún no me he sincronizado con los demás."],
 "devices.dialog": ["Estoy con {names}.", "Somos {count} más: {names}."],
 "devices_none.dialog": ["Aún no se ha unido ningún otro dispositivo."],
 "alone.dialog": ["Aún no comparto con otros dispositivos. Puedes configurarlo en el panel de control, en Mis dispositivos."],
 "no_plugin.dialog": ["Aquí no puedo compartir con otros dispositivos: el plugin de sincronización no está instalado."],
 "and.dialog": ["y"],
 "ago_now.dialog": ["ahora mismo"],
 "ago_minutes.dialog": ["hace {n} minutos"],
 "ago_hours.dialog": ["hace {n} horas"],
 "examples": ["Sincronízate con mis otros dispositivos", "¿Cuándo te sincronizaste por última vez?", "¿Con qué dispositivos estás?"],
}
L["it-IT"] = {
 "name": "I miei dispositivi",
 "description": "Chiedi all'assistente degli altri dispositivi con cui condivide: sincronizza ora, quando l'ha fatto l'ultima volta e con quali dispositivi è.",
 "sync_now.intent": ["sincronizza(ti|) (ora|con i miei altri dispositivi|con gli altri)", "prendi le novità dai miei (altri |)dispositivi", "mettiti in pari con i miei altri dispositivi"],
 "last_sync.intent": ["quando ti sei sincronizzato l'ultima volta", "sei in pari con (gli altri|i miei altri dispositivi)", "quando hai sentito l'ultima volta i miei altri dispositivi"],
 "devices.intent": ["con quali dispositivi (sei|condividi)", "(quali|quanti) dispositivi (ho|abbiamo)", "con chi sei"],
 "syncing.dialog": ["Prendo le novità dagli altri tuoi dispositivi.", "Un attimo, mi metto in pari con gli altri."],
 "synced.dialog": ["Fatto. Sono in pari con {others}.", "Tutto in pari con {others}."],
 "offline.dialog": ["Ora non raggiungo gli altri tuoi dispositivi. Continuerò a provare.", "Gli altri non sono raggiungibili adesso, ma mi rimetterò in pari più tardi."],
 "last_sync.dialog": ["Ero in pari con gli altri {when}.", "Ho sentito gli altri tuoi dispositivi {when}."],
 "not_yet.dialog": ["Non mi sono ancora sincronizzato con gli altri."],
 "devices.dialog": ["Sono con {names}.", "Siamo altri {count}: {names}."],
 "devices_none.dialog": ["Non si è ancora unito nessun altro dispositivo."],
 "alone.dialog": ["Non condivido ancora con altri dispositivi. Puoi impostarlo nel pannello di controllo, in I miei dispositivi."],
 "no_plugin.dialog": ["Qui non posso condividere con altri dispositivi: il plugin di sincronizzazione non è installato."],
 "and.dialog": ["e"],
 "ago_now.dialog": ["proprio ora"],
 "ago_minutes.dialog": ["{n} minuti fa"],
 "ago_hours.dialog": ["{n} ore fa"],
 "examples": ["Sincronizzati con i miei altri dispositivi", "Quando ti sei sincronizzato l'ultima volta?", "Con quali dispositivi sei?"],
}
L["nl-NL"] = {
 "name": "Mijn apparaten",
 "description": "Vraag de assistent naar de andere apparaten waarmee hij deelt: nu synchroniseren, wanneer hij dat het laatst deed, en met welke apparaten hij samen is.",
 "sync_now.intent": ["synchroniseer (nu|met mijn andere apparaten|met de anderen)", "haal het nieuws van mijn (andere |)apparaten", "werk je bij met mijn andere apparaten"],
 "last_sync.intent": ["wanneer heb je het laatst gesynchroniseerd", "ben je gelijk met (de anderen|mijn andere apparaten)", "wanneer heb je het laatst iets van mijn andere apparaten gehoord"],
 "devices.intent": ["met welke apparaten (ben je samen|deel je)", "(welke|hoeveel) apparaten (heb ik|hebben we)", "met wie ben je samen"],
 "syncing.dialog": ["Ik haal het nieuws van je andere apparaten.", "Even bijwerken met de anderen."],
 "synced.dialog": ["Klaar. Ik ben gelijk met {others}.", "Helemaal bij met {others}."],
 "offline.dialog": ["Ik kan je andere apparaten nu niet bereiken. Ik blijf het proberen.", "De anderen zijn nu buiten bereik, maar ik haal het later in."],
 "last_sync.dialog": ["Ik was {when} gelijk met de anderen.", "Ik hoorde {when} voor het laatst van je andere apparaten."],
 "not_yet.dialog": ["Ik ben nog niet gelijk geweest met de anderen."],
 "devices.dialog": ["Ik ben samen met {names}.", "We zijn er nog {count}: {names}."],
 "devices_none.dialog": ["Er zijn nog geen andere apparaten bijgekomen."],
 "alone.dialog": ["Ik deel nog niet met andere apparaten. Je kunt het instellen in het configuratiescherm, onder Mijn apparaten."],
 "no_plugin.dialog": ["Ik kan hier niet met andere apparaten delen: de synchronisatie-plugin is niet geïnstalleerd."],
 "and.dialog": ["en"],
 "ago_now.dialog": ["zojuist"],
 "ago_minutes.dialog": ["{n} minuten geleden"],
 "ago_hours.dialog": ["{n} uur geleden"],
 "examples": ["Synchroniseer met mijn andere apparaten", "Wanneer heb je het laatst gesynchroniseerd?", "Met welke apparaten ben je samen?"],
}
L["pt-PT"] = {
 "name": "Os meus dispositivos",
 "description": "Pergunta ao assistente pelos outros dispositivos com que partilha: sincronizar agora, quando o fez da última vez, e com que dispositivos está.",
 "sync_now.intent": ["sincroniza(-te|) (agora|com os meus outros dispositivos|com os outros)", "vai buscar as novidades dos meus (outros |)dispositivos", "põe-te em dia com os meus outros dispositivos"],
 "last_sync.intent": ["quando te sincronizaste pela última vez", "estás em dia com (os outros|os meus outros dispositivos)", "quando tiveste notícias dos meus outros dispositivos"],
 "devices.intent": ["com que dispositivos (estás|partilhas)", "(que|quantos) dispositivos (tenho|temos)", "com quem estás"],
 "syncing.dialog": ["Vou buscar as novidades dos teus outros dispositivos.", "Um momento, ponho-me em dia com os outros."],
 "synced.dialog": ["Pronto. Estou em dia com {others}.", "Tudo em dia com {others}."],
 "offline.dialog": ["Agora não chego aos teus outros dispositivos. Vou continuar a tentar.", "Os outros estão fora de alcance agora, mas ponho-me em dia mais tarde."],
 "last_sync.dialog": ["Estive em dia com os outros {when}.", "Tive notícias dos teus outros dispositivos {when}."],
 "not_yet.dialog": ["Ainda não me sincronizei com os outros."],
 "devices.dialog": ["Estou com {names}.", "Somos mais {count}: {names}."],
 "devices_none.dialog": ["Ainda não se juntou nenhum outro dispositivo."],
 "alone.dialog": ["Ainda não partilho com outros dispositivos. Podes configurar isso no painel de controlo, em Os meus dispositivos."],
 "no_plugin.dialog": ["Aqui não consigo partilhar com outros dispositivos: o plugin de sincronização não está instalado."],
 "and.dialog": ["e"],
 "ago_now.dialog": ["agora mesmo"],
 "ago_minutes.dialog": ["há {n} minutos"],
 "ago_hours.dialog": ["há {n} horas"],
 "examples": ["Sincroniza-te com os meus outros dispositivos", "Quando te sincronizaste pela última vez?", "Com que dispositivos estás?"],
}
L["pt-BR"] = {
 "name": "Meus dispositivos",
 "description": "Pergunte ao assistente sobre os outros dispositivos com que ele compartilha: sincronizar agora, quando fez isso pela última vez e com quais dispositivos ele está.",
 "sync_now.intent": ["sincroniza(r|) (agora|com meus outros dispositivos|com os outros)", "pega as novidades dos meus (outros |)dispositivos", "se atualiza com meus outros dispositivos"],
 "last_sync.intent": ["quando você sincronizou pela última vez", "você está em dia com (os outros|meus outros dispositivos)", "quando você teve notícias dos meus outros dispositivos"],
 "devices.intent": ["com quais dispositivos você (está|compartilha)", "(quais|quantos) dispositivos (eu tenho|a gente tem)", "com quem você está"],
 "syncing.dialog": ["Vou pegar as novidades dos seus outros dispositivos.", "Um momento, vou me atualizar com os outros."],
 "synced.dialog": ["Pronto. Estou em dia com {others}.", "Tudo atualizado com {others}."],
 "offline.dialog": ["Não consigo alcançar seus outros dispositivos agora. Vou continuar tentando.", "Os outros estão fora de alcance agora, mas eu me atualizo mais tarde."],
 "last_sync.dialog": ["Estive em dia com os outros {when}.", "Tive notícias dos seus outros dispositivos {when}."],
 "not_yet.dialog": ["Ainda não sincronizei com os outros."],
 "devices.dialog": ["Estou com {names}.", "Somos mais {count}: {names}."],
 "devices_none.dialog": ["Nenhum outro dispositivo entrou ainda."],
 "alone.dialog": ["Ainda não compartilho com outros dispositivos. Você pode configurar isso no painel de controle, em Meus dispositivos."],
 "no_plugin.dialog": ["Aqui não consigo compartilhar com outros dispositivos: o plugin de sincronização não está instalado."],
 "and.dialog": ["e"],
 "ago_now.dialog": ["agora mesmo"],
 "ago_minutes.dialog": ["há {n} minutos"],
 "ago_hours.dialog": ["há {n} horas"],
 "examples": ["Sincroniza com meus outros dispositivos", "Quando você sincronizou pela última vez?", "Com quais dispositivos você está?"],
}
L["ca-ES"] = {
 "name": "Els meus dispositius",
 "description": "Pregunta a l'assistent pels altres dispositius amb què comparteix: sincronitzar ara, quan ho va fer per última vegada i amb quins dispositius està.",
 "sync_now.intent": ["sincronitza't (ara|amb els meus altres dispositius|amb els altres)", "porta les novetats dels meus (altres |)dispositius", "posa't al dia amb els meus altres dispositius"],
 "last_sync.intent": ["quan et vas sincronitzar per última vegada", "estàs al dia amb (els altres|els meus altres dispositius)", "quan vas saber res dels meus altres dispositius"],
 "devices.intent": ["amb quins dispositius (estàs|comparteixes)", "(quins|quants) dispositius (tinc|tenim)", "amb qui estàs"],
 "syncing.dialog": ["Porto les novetats dels teus altres dispositius.", "Un moment, em poso al dia amb els altres."],
 "synced.dialog": ["Fet. Estic al dia amb {others}.", "Tot al dia amb {others}."],
 "offline.dialog": ["Ara no arribo als teus altres dispositius. Ho continuaré provant.", "Els altres ara són fora d'abast, però em posaré al dia més tard."],
 "last_sync.dialog": ["Vaig estar al dia amb els altres {when}.", "Vaig saber dels teus altres dispositius {when}."],
 "not_yet.dialog": ["Encara no m'he sincronitzat amb els altres."],
 "devices.dialog": ["Estic amb {names}.", "Som {count} més: {names}."],
 "devices_none.dialog": ["Encara no s'hi ha afegit cap altre dispositiu."],
 "alone.dialog": ["Encara no comparteixo amb altres dispositius. Ho pots configurar al tauler de control, a Els meus dispositius."],
 "no_plugin.dialog": ["Aquí no puc compartir amb altres dispositius: el connector de sincronització no està instal·lat."],
 "and.dialog": ["i"],
 "ago_now.dialog": ["ara mateix"],
 "ago_minutes.dialog": ["fa {n} minuts"],
 "ago_hours.dialog": ["fa {n} hores"],
 "examples": ["Sincronitza't amb els meus altres dispositius", "Quan et vas sincronitzar per última vegada?", "Amb quins dispositius estàs?"],
}
L["gl-ES"] = {
 "name": "Os meus dispositivos",
 "description": "Pregúntalle ao asistente polos outros dispositivos cos que comparte: sincronizar agora, cando o fixo por última vez e con que dispositivos está.",
 "sync_now.intent": ["sincronízate (agora|cos meus outros dispositivos|cos outros)", "trae as novidades dos meus (outros |)dispositivos", "ponte ao día cos meus outros dispositivos"],
 "last_sync.intent": ["cando te sincronizaches por última vez", "estás ao día (cos outros|cos meus outros dispositivos)", "cando souberches dos meus outros dispositivos"],
 "devices.intent": ["con que dispositivos (estás|compartes)", "(que|cantos) dispositivos (teño|temos)", "con quen estás"],
 "syncing.dialog": ["Traio as novidades dos teus outros dispositivos.", "Un momento, póñome ao día cos outros."],
 "synced.dialog": ["Feito. Estou ao día con {others}.", "Todo ao día con {others}."],
 "offline.dialog": ["Agora non chego aos teus outros dispositivos. Seguirei intentándoo.", "Os outros están agora fóra de alcance, pero poñereime ao día máis tarde."],
 "last_sync.dialog": ["Estiven ao día cos outros {when}.", "Souben dos teus outros dispositivos {when}."],
 "not_yet.dialog": ["Aínda non me sincronicei cos outros."],
 "devices.dialog": ["Estou con {names}.", "Somos {count} máis: {names}."],
 "devices_none.dialog": ["Aínda non se uniu ningún outro dispositivo."],
 "alone.dialog": ["Aínda non comparto con outros dispositivos. Podes configuralo no panel de control, en Os meus dispositivos."],
 "no_plugin.dialog": ["Aquí non podo compartir con outros dispositivos: o complemento de sincronización non está instalado."],
 "and.dialog": ["e"],
 "ago_now.dialog": ["agora mesmo"],
 "ago_minutes.dialog": ["hai {n} minutos"],
 "ago_hours.dialog": ["hai {n} horas"],
 "examples": ["Sincronízate cos meus outros dispositivos", "Cando te sincronizaches por última vez?", "Con que dispositivos estás?"],
}
L["eu-ES"] = {
 "name": "Nire gailuak",
 "description": "Galdetu laguntzaileari partekatzen duen beste gailuei buruz: sinkronizatu orain, noiz egin zuen azkenekoz eta zein gailurekin dagoen.",
 "sync_now.intent": ["sinkronizatu (orain|nire beste gailuekin|besteekin)", "ekarri nire (beste |)gailuen berriak", "jarri egunean nire beste gailuekin"],
 "last_sync.intent": ["noiz sinkronizatu zinen azkenekoz", "egunean zaude (besteekin|nire beste gailuekin)", "noiz izan zenituen azkenekoz nire beste gailuen berriak"],
 "devices.intent": ["zein gailurekin (zaude|partekatzen duzu)", "(zein|zenbat) gailu (ditut|ditugu)", "norekin zaude"],
 "syncing.dialog": ["Zure beste gailuen berriak ekarriko ditut.", "Itxaron, besteekin egunean jarriko naiz."],
 "synced.dialog": ["Eginda. Egunean nago {others} gailuekin.", "Dena egunean {others} gailuekin."],
 "offline.dialog": ["Orain ezin ditut zure beste gailuak iritsi. Saiatzen jarraituko dut.", "Besteak orain ezin dira iritsi, baina geroago jarriko naiz egunean."],
 "last_sync.dialog": ["Besteekin egunean egon nintzen {when}.", "Zure beste gailuen berriak izan nituen {when}."],
 "not_yet.dialog": ["Oraindik ez naiz besteekin sinkronizatu."],
 "devices.dialog": ["Hauekin nago: {names}.", "Beste {count} gara: {names}."],
 "devices_none.dialog": ["Oraindik ez da beste gailurik batu."],
 "alone.dialog": ["Oraindik ez dut beste gailuekin partekatzen. Kontrol-panelean konfigura dezakezu, Nire gailuak atalean."],
 "no_plugin.dialog": ["Hemen ezin dut beste gailuekin partekatu: sinkronizazio-plugina ez dago instalatuta."],
 "and.dialog": ["eta"],
 "ago_now.dialog": ["oraintxe"],
 "ago_minutes.dialog": ["duela {n} minutu"],
 "ago_hours.dialog": ["duela {n} ordu"],
 "examples": ["Sinkronizatu nire beste gailuekin", "Noiz sinkronizatu zinen azkenekoz?", "Zein gailurekin zaude?"],
}

# Swedish and Norwegian Bokmål are machine translated (emkay-voice/design#3)
L['sv-SE'] = {
 "name": "Mina enheter",
 "description": "Fråga assistenten om de andra enheterna den delar med: synka nu, när den senast gjorde det, och vilka enheter den är tillsammans med.",
 "sync_now.intent": [
  "(synkronisera|synka) (nu|med mina andra enheter|med de andra)",
  "hämta (nytt|det nya) från mina (andra |)enheter",
  "(uppdatera|kom i takt) med mina andra enheter"
 ],
 "last_sync.intent": [
  "när synkroniserade du senast",
  "är du i takt med (de andra|mina andra enheter)",
  "när hörde du senast från mina andra enheter"
 ],
 "devices.intent": [
  "vilka enheter (är du tillsammans med|delar du med)",
  "(vilka|hur många) enheter har (jag|vi)",
  "vem är du tillsammans med"
 ],
 "syncing.dialog": [
  "Jag hämtar nytt från dina andra enheter.",
  "Låt mig komma i takt med de andra."
 ],
 "synced.dialog": [
  "Klart. Jag är i takt med {others}.",
  "Nu är jag i takt med {others}."
 ],
 "offline.dialog": [
  "Jag kan inte nå dina andra enheter just nu. Jag försöker igen.",
  "De andra är utom räckhåll just nu, men jag kommer ikapp senare."
 ],
 "last_sync.dialog": [
  "Jag var senast i takt med de andra {when}.",
  "Jag hörde senast från dina andra enheter {when}."
 ],
 "not_yet.dialog": [
  "Jag har inte varit i takt med de andra än."
 ],
 "devices.dialog": [
  "Jag är tillsammans med {names}.",
  "Vi är {count} till: {names}."
 ],
 "devices_none.dialog": [
  "Inga andra enheter har gått med än."
 ],
 "alone.dialog": [
  "Jag delar inte med andra enheter än. Du kan ställa in det i kontrollpanelen, under Mina enheter."
 ],
 "no_plugin.dialog": [
  "Jag kan inte dela med andra enheter här: synk-pluginet är inte installerat."
 ],
 "and.dialog": [
  "och"
 ],
 "ago_now.dialog": [
  "nyss"
 ],
 "ago_minutes.dialog": [
  "för {n} minuter sedan"
 ],
 "ago_hours.dialog": [
  "för {n} timmar sedan"
 ],
 "examples": [
  "Synkronisera med mina andra enheter",
  "När synkroniserade du senast?",
  "Vilka enheter är du tillsammans med?"
 ]
}
L['nb-NO'] = {
 "name": "Mine enheter",
 "description": "Spør assistenten om de andre enhetene den deler med: synk nå, når den sist gjorde det, og hvilke enheter den er sammen med.",
 "sync_now.intent": [
  "(synkroniser|synk) (nå|med mine andre enheter|med de andre)",
  "hent (nytt|det nye) fra mine (andre |)enheter",
  "(oppdater|kom i takt) med mine andre enheter"
 ],
 "last_sync.intent": [
  "når synkroniserte du sist",
  "er du i takt med (de andre|mine andre enheter)",
  "når hørte du sist fra mine andre enheter"
 ],
 "devices.intent": [
  "hvilke enheter (er du sammen med|deler du med)",
  "(hvilke|hvor mange) enheter har (jeg|vi)",
  "hvem er du sammen med"
 ],
 "syncing.dialog": [
  "Jeg henter nytt fra de andre enhetene dine.",
  "La meg komme i takt med de andre."
 ],
 "synced.dialog": [
  "Ferdig. Nå er jeg i takt med {others}.",
  "Da er jeg i takt med {others}."
 ],
 "offline.dialog": [
  "Jeg får ikke kontakt med de andre enhetene dine akkurat nå. Jeg prøver igjen.",
  "De andre er utenfor rekkevidde akkurat nå, men jeg tar det igjen senere."
 ],
 "last_sync.dialog": [
  "Jeg var sist i takt med de andre {when}.",
  "Jeg hørte sist fra de andre enhetene dine {when}."
 ],
 "not_yet.dialog": [
  "Jeg har ikke vært i takt med de andre ennå."
 ],
 "devices.dialog": [
  "Jeg er sammen med {names}.",
  "Vi er {count} til: {names}."
 ],
 "devices_none.dialog": [
  "Ingen andre enheter har blitt med ennå."
 ],
 "alone.dialog": [
  "Jeg deler ikke med andre enheter ennå. Det kan du sette opp i kontrollpanelet under Mine enheter."
 ],
 "no_plugin.dialog": [
  "Jeg kan ikke dele med andre enheter her: synk-pluginen er ikke installert."
 ],
 "and.dialog": [
  "og"
 ],
 "ago_now.dialog": [
  "akkurat nå"
 ],
 "ago_minutes.dialog": [
  "for {n} minutter siden"
 ],
 "ago_hours.dialog": [
  "for {n} timer siden"
 ],
 "examples": [
  "Synkroniser med mine andre enheter",
  "Når synkroniserte du sist?",
  "Hvilke enheter er du sammen med?"
 ]
}

SKILL_ID = "ovos-skill-my-devices.emkay-voice"
NOT_FILES = ("name", "description", "examples")


def main():
    root = Path(__file__).resolve().parents[1] / "locale"
    files = [k for k in L["en-US"] if k not in NOT_FILES]
    for lang, table in L.items():
        if set(table) != set(L["en-US"]):
            raise SystemExit(f"{lang}: {sorted(set(table) ^ set(L['en-US']))}")
        folder = root / lang
        folder.mkdir(parents=True, exist_ok=True)
        for name in files:
            (folder / name).write_text("\n".join(table[name]) + "\n", encoding="utf-8")
        (folder / "skill.json").write_text(json.dumps({
            "skill_id": SKILL_ID, "source": "https://github.com/emkay-voice/ovos-skill-my-devices",
            "package_name": "ovos-skill-my-devices", "pip_spec": "ovos-skill-my-devices", "license": "Apache-2.0",
            "author": "emkay-voice", "name": table["name"], "description": table["description"],
            "examples": table["examples"], "tags": ["sync", "devices", "emkay"],
            "icon": "https://raw.githubusercontent.com/emkay-voice/ovos-skill-my-devices/main/icon.png",
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(L)} languages")


if __name__ == "__main__":
    main()
