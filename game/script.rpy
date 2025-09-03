# The script of the game goes in this file.

image bg black = "#000"

image jdand = Placeholder("boy")
image usc = Placeholder("boy")
image chi = Placeholder("boy")
image rosi = Placeholder("girl")

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define chi = Character("Chiarchiaro")
define ros = Character("Rosinella")
define jdand = Character("Giudice D'Andrea")
define usc = Character("Marranca")
define judge1 = Character("Giudice 1")
define judge2 = Character("Giudice 2")
define judge3 = Character("Giudice 3")
define three = Character("Tutti")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room judge

    "" "..."

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show jdand at left
    with dissolve

    show jdand at right 
    with move

    jdand "Via, dentro! E su, pigrone! Oh! Finalmente… Zitto adesso, al solito, e lasciami amministrare la giustizia a questi poveri piccoli uomini feroci."

    #play sound "bell_ring.ogg"
    show usc at left with dissolve
    usc "Comandi, signor cavaliere!" with hpunch

    jdand "Ecco, Marranca andate al vicolo del Forno, qua vicino; a casa del Chiàrchiaro"

    show usc surprised
    pause 0.5
    show usc corna

    usc "Per amor di Dio, non lo nomini, signor cavaliere!" with hpunch

    show jdand angry
    jdand "Basta, perdio! Vi proibisco di manifestare così, davanti a me, la vostra bestialità, a danno d'un pover'uomo."  with hpunch
    jdand "E sia detto una volta per sempre."

    show usc desperate
    usc "Mi scusi, signor cavaliere. L'ho detto anche per il suo bene!"

    jdand "Ah, seguitate?"
    
    usc "Non parlo più."

    show usc
    show jdand
    usc "Che vuole che vada a fare in casa di..."
    usc "...di questo..."
    usc "...di questo galantuomo?"

    jdand "Gli direte che il giudice istruttore ha da parlargli, e lo introdurrete subito da me."

    usc "Subito, va bene, signor cavaliere. Ha altri comandi?"

    jdand "Nient'altro. Andate"
    

    show usc at offscreenleft
    with move

    hide usc 
    
    transform left1:
        xalign 0.05
        yalign 1.0
    transform left2:
        xalign 0.1
        yalign 1.0
    transform left3:
        xalign 0.15
        yalign 1.0

    show judge1 at offscreenleft
    show judge2 at offscreenleft
    show judge3 at offscreenleft

    pause 1.0

    show judge1 at left3
    with move

    judge1 "Che dice eh, questo signor cardellino?"
    
    show judge2 at left2
    with move

    judge2 "Ma sai che sei davvero curioso con codesto cardellino che ti porti appresso?"

    show judge3 at left1
    with move

    judge3 "Tutto il paese ti chiama il Giudice Cardello"

    judge1 "Dov'è, dov'è la gabbiolina con cui te lo porti?"

    judge2 "Eccola qua! Signori miei, guardate cose da bambini! Un uomo serio…"

    jdand "Ah, io, cose da bambini, per codesta gabbiola? E voi, allora, parati così?"

    judge3 "Ohè, ohè, rispettiamo la toga!"

    jdand "Ma andate là, non scherziamo! Samo in “camera caritatis”." with hpunch
    jdand "Ragazzo, giocavo coi miei compagni “al tribunale”."
    jdand "Uno faceva da imputato; uno, da presidente; poi, altri da giudici, da avvocati…"
    jdand "Ci avrete giocato anche voi."
    jdand "Vi assicuro, che eravamo più serii allora!"

    judge1 "Eh, altro!"

    judge2 "Finiva sempre a legnate!"

    judge3 "Ecco qua: cicatrice d'una pietrata che mi tirò un avvocato difensore mentre fungevo da regio procuratore!"

    jdand "Tutto il bello era nella toga con cui ci paravamo."
    jdand "Nella toga era la grandezza, e dentro di essa noi eravamo bambini."
    jdand "Ora è al contrario: noi, grandi, e la toga, il giuoco di quand'eravamo bambini"
    jdand "Ci vuole un gran coraggio a prenderla sul serio!"

    show jdand fasicolo

    jdand "Ecco qua, signori miei."

    jdand "Io debbo istruire questo processo."
    jdand "Niente di più iniquo di questo processo."
    jdand "Iniquo, perché include la più spietata ingiustizia contro la quale un pover'uomo tenta disperatamente di ribellarsi, senza nessuna probabilità di scampo"

    show jdand

    jdand "C'è una vittima qua, che non può prendersela con nessuno!"
    jdand "Ha voluto, in questo processo, prendersela con due, coi primi due che gli sono capitati sotto mano e, sissignori, la giustizia deve dargli torto, torto, torto, senza remissione, ribadendo così, ferocemente, la iniquità di cui questo pover'uomo è vittima."

    judge1 "Ma che processo è?"

    jdand "Quello intentato da Rosario Chiàrchiaro"

    show judge1 surprised
    show judge2 surprised
    show judge3 surprised

    three "Per la Madonna Santissima!" with hpunch
    three "Tocca ferro!" with hpunch
    three "Ti vuoi star zitto?" with hpunch

    jdand "Ecco, vedete? E dovreste proprio voi rendere giustizia a questo pover'uomo!"

    judge1 "Ma che giustizia! È un pazzo!"

    jdand "Un disgraziato!"

    judge2 "Sarà magari un disgraziato! Ma scusa, è pure un pazzo!"
    judge2 "Ha sporto querela per diffamazione, contro il figlio del sindaco, nientemeno, e anche…"

    jdand "Contro l'assessore Fazio…"

    judge3 "Per diffamazione?"

    show judge1
    show judge2
    show judge3

    judge1 "Già, capisci?"
    judge1 "Perché dice, li sorprese nell'atto che facevano gli scongiuri al suo passaggio."

    judge2 "Ma che diffamazione, se in tutto il paese, da almeno due anni, è diffusissima la sua fama di jettatore?"

    jdand "E innumerevoli testimonii possono venire in tribunale a giurare che in tante e tante occasioni ha dato segno di conoscere questa sua fama, ribellandosi con proteste violente!"

    judge1 "Ah, vedi? Lo dici tu stesso!"

    judge2 "Come condannare, in coscienza, il figliuolo del sindaco e l'assessore Fazio quali diffamatori per aver fatto, vedendolo passare, il gesto che da tempo sogliono fare apertamente tutti?"

    jdand "E primi fra tutti vojaltri?"

    three "Ma certo! È terribile, sai?"
    three "Dio ne liberi e scampi!" with hpunch

    jdand "E poi vi fate meraviglia, amici miei, che io mi porti qua il cardellino…"

    jdand "Eppure, me lo porto, voi lo sapete, perché sono rimasto solo da un anno."
    jdand "Era di mia madre quel cardellino; e per me è il ricordo vivo di lei, non me ne so staccare."
    
    show jdand commosso

    jdand "Gli parlo, imitando, così, col fischio, il suo verso, e lui mi risponde."
    jdand "Io non so che gli dico; ma lui, se mi risponde, è segno che coglie qualche senso nei suoni che gli faccio"

    jdand "Tale e quale come noi, amici miei, quando crediamo che la natura ci parli con la poesia dei suoi fiori, o con le stelle del cielo, mentre la natura forse non sa neppure che noi esistiamo."
    
    show jdand

    judge1 "Séguita, séguita, mio caro, con codesta filosofia, e vedrai come finirai contento!"

    show usc at left
    with dissolve

    usc "Permesso?"

    jdand "Avanti, Marranca."

    usc "Lui in casa non c'era, signor cavaliere."
    usc "Ho lasciato detto a una delle figliuole che, appena arriva, lo mandino qua."
    usc "È venuta intanto con me la minore delle figliuole, Rosinella."
    usc "Se Vossignoria vuol riceverla…"

    jdand "Ma no, io voglio parlare con lui!"

    usc "Dice che vuol rivolgerle non so che preghiera, signor cavaliere."
    usc "È tutta impaurita."

    judge1 "Noi ce n'andiamo."
    judge1 "A rivederci, D'Andrea"

    jdand "Fate passare"

    show usc at center 
    with move

    show judge3 at offscreenleft
    with move
    show judge2 at offscreenleft
    with move
    show judge1 at offscreenleft
    with move

    hide judge2
    hide judge2
    hide judge3

    show usc at left1
    with move
    
    usc "Subito, signor cavaliere"

    show rosi at left
    with move

    ros "Permesso?"

    jdand "Avanti, avanti"

    show rosi at center
    with move

    show usc at offscreenleft
    with move

    ros "Serva di Vossignoria. Ah, Gesù mio, signor giudice, Vossignoria ha fatto chiamare mio padre?" with hpunch
    ros "Che cosa è stato, signor giudice?" with hpunch
    ros "Perché? Non abbiamo più sangue nelle vene, dallo spavento" 

    jdand "Calmatevi! Di che vi spaventate?"

    ros "È che noi, Eccellenza, non abbiamo avuto mai da fare con la giustizia!"

    jdand "Vi fa tanto terrore, la giustizia?"

    ros "Sissignore. Le dico, non abbiamo più sangue nelle vene!"
    ros "La mala gente, Eccellenza, ha da fare con la giustizia."
    ros "Noi siamo quattro poveri disgraziati."
    ros "E se anche la giustizia ora si mette contro di noi…"

    jdand "Ma no. Chi ve l'ha detto? State tranquilla."
    jdand "La giustizia non si mette contro di voi."

    ros "E perché allora Vossignoria ha fatto chiamare mio padre?"

    jdand "Perché vostro padre vuol mettersi lui contro la giustizia."

    ros "Mio padre? Che dice!"

    jdand "Non vi spaventate. Vedete che sorrido… Ma come?"
    jdand "Non sapete che vostro padre s'è querelato contro il figlio del sindaco e l'assessore Fazio?"

    ros "Mio padre?"
    ros "Nossignore! Non ne sappiamo nulla!"
    ros "Mio padre s'è querelato?"

    show jdand fasicolo
    jdand "Ecco qua gli atti!"
    
    show jdand

    show rosi disperata
    ros "Dio mio! Dio mio! Non gli dia retta, signor giudice!"  with hpunch
    ros "È come impazzito mio padre da più d'un mese!" 
    ros "Non lavora più da un anno, capisce?"
    ros "Perché l'hanno cacciato via, l'hanno gettato in mezzo a una strada; fustigato da tutti, sfuggito da tutto il paese come un appestato!"
    ros " Ah, s'è querelato? Contro il figlio del sindaco s'è querelato?"
    ros "È pazzo! È pazzo!" with hpunch
    ros "Questa guerra infame che gli fanno tutti, con questa fama che gli hanno fatto, l'ha levato di cervello!"
    ros "Per carità, signor giudice, gliela faccia ritirare codesta querela!"
    ros "Gliela faccia ritirare!" with hpunch

    jdand "Ma sì, carina! Voglio proprio questo."
    jdand "E l'ho fatto chiamare per questo. Spero che ci riuscirò."
    jdand "Ma voi sapete è molto più facile fare il male che il bene."

    show rosi surprised
    ros "Come, Eccellenza! Per Vossignoria?"

    jdand "Anche per me. Perché il male, carina, si può fare a tutti e da tutti; il bene, solo a coloro che ne hanno bisogno."

    show rosi
    ros "E lei crede che mio padre non ne abbia bisogno?"

    jdand " Lo credo, lo credo."
    jdand "Ma è che questo bisogno d'aver fatto il bene, figliuola, rende spesso così nemici gli animi di coloro che si vorrebbero beneficare, che il beneficio diventa difficilissimo."
    jdand "Capite?"

    ros "Nossignore, non capisco. Ma faccia di tutto Vossignoria!"
    ros "Per nojaltri non c'è più bene, non c'è più pace, in questo paese."

    jdand "E non potreste andar via da questo paese?"

    ros "Dove? Ah, Vossignoria non lo sa com'è!"
    ros "Ce la portiamo appresso, la fama, dovunque andiamo." 
    ros "Non si leva più neppure col coltello."
    ros "Ah, se vedesse mio padre, come s'è ridotto! S'è fatto crescere la barba."
    ros "Una barbaccia, che pare un gufo… e s'è tagliato e cucito da sé un certo abito." 
    ros "Eccellenza, che quando se lo metterà, farà spaventare la gente, fuggire i cani finanche!"

    jdand "E perché?"

    ros "Se lo sa lui perché!"
    ros "È come impazzito, le dico!"
    ros "Gliela faccia, gliela faccia ritirare la querela, per carità!"

    jdand "Chi è?"
    jdand "Avanti."

    show usc at offscreenleft
    show usc at left
    with move
    usc "Eccolo, signor cavaliere!"
    usc "Che… che debbo fare?"

    show rosi surprised
    ros "Mio padre?" with hpunch
    show rosi disperata
    ros "Dio! Dio! Non mi faccia trovare qua, Eccellenza, per carità!" with hpunch

    jdand "Perché? Che cos'è?"
    jdand "Vi mangia, se vi trova qua?"

    show rosi
    ros "Nossignore. Ma non vuole che usciamo di casa. Dove mi nascondo?"

    jdand "Ecco. Non temete."
    jdand "Andate via di qua; poi girate per il corridojo e troverete l'uscita."

    show rosi at offscreenright
    with move
    ros "Sissignore, grazie. Mi raccomando a Vossignoria! Serva sua."

    jdand "Introducetelo."

    usc "Avanti, avanti… introducetevi… "

    show chi at offscreenleft
    show chi at left 
    with move
    pause 0.5
    show chi at center 
    with move

    show usc at offscreenleft
    with move

    show jdand angry
    jdand "Ma fatemi il piacere!"
    jdand "Che storie son queste! Vergognatevi!"

    show chi smile
    chi "Lei dunque non ci crede?"

    jdand "V'ho detto di farmi il piacere!"
    jdand "Non facciamo scherzi, via, caro Chiàrchiaro!"
    jdand "Sedete, sedete qua! Gli s'accosta e fa per posargli una mano sulla spalla."

    show chi disgusted
    chi "Non mi s'accosti! Se ne guardi bene!"
    chi "Vuol perdere la vista degli occhi?"

    show jdand
    jdand "Seguitate… Quando sarete comodo…"
    jdand "Vi ho mandato a chiamare per il vostro bene."
    jdand "Là c'è una sedia sedete."

    show chi
    chi "Per il mio bene…"
    chi "Per il mio bene, lei dice…"
    chi "Ha il coraggio di dire per il mio bene!"
    chi "E lei si figura di fare il mio bene, signor giudice, dicendo che non crede alla jettatura?"

    jdand "Volete che vi dica che ci credo?"
    jdand "Vi dirò che ci credo! Va bene?"

    chi "Nossignore! Lei ci ha da credere sul serio, ..."
    chi "...sul se-ri-o!" with hpunch
    chi "Non solo, ma deve dimostrarlo istruendo il processo."

    jdand "Ah, vedete questo sarà un po' difficile."

    chi "E allora me ne vado."

    show chi at left
    with move

    jdand "Eh, via! Sedete!"
    jdand "V'ho detto di non fare storie!"

    show chi at center 
    with move
    chi "Io, storie? Non mi cimenti; o ne farà una tale esperienza…"
    chi "Si tocchi, si tocchi!"

    jdand "Ma io non mi tocco niente."

    chi "Si tocchi, le dico!" with hpunch
    chi "Sono terribile, sa?"

    show jdand angry
    jdand "Basta, Chiàrchiaro!" with hpunch
    jdand "Non mi seccate. Sedete e vediamo d'intenderci."
    jdand "Vi ho fatto chiamare per dimostrarvi che la via che avete preso non è propriamente quella che possa condurvi a buon porto"

    chi "Signor giudice, io sono con le spalle al muro dentro un vicolo cieco."
    chi "Di che porto, di che via mi parla?"

    show jdand index
    jdand "Di questa per cui vi vedo incamminato e di quella là della querela che avete sporto."
    jdand "Già l'una e l'altra, scusate, sono tra loro così."

    chi "Nossignore. Pare a lei, signor giudice."

    show jdand
    jdand "Come no?"
    jdand "Là nel processo, accusate come diffamatori due, perché vi credono jettatore; e ora qua vi presentate a me, parato così, in vesti di jettatore, e pretendete anzi ch'io creda alla vostra jettatura."

    chi "Sissignore. Perfettamente."

    jdand "E non pare anche a voi che ci sia contraddizione?"

    chi "Mi pare, signor giudice, un'altra cosa."
    chi "Che lei non capisce niente!"

    jdand "Dite, dite, caro Chiàrchiaro!"
    jdand "Forse è una sacrosanta verità, questa che mi dite."
    jdand "Ma abbiate la bontà di spiegarmi perché non capisco niente"

    chi "La servo subito."
    chi "Non solo le farò vedere che lei non capisce niente; ma anche toccare con mano che lei è un mio nemico"

    jdand "Io?"

    chi "Lei, lei, sissignore."
    chi "Mi dica un po': sa o non sa che il figlio del sindaco ha chiesto il patrocinio dell'avvocato Lorecchio?"

    jdand "Lo so."

    chi "E lo sa che io, io, Rosario Chiàrchiaro, io stesso sono andato dall'avvocato Lorecchio a dargli sottomano tutte le prove del fatto,"
    chi "cioè, che non solo io mi ero accorto da più di un anno che tutti, vedendomi passare, facevano le corna e altri scongiuri più o meno puliti;"
    chi "ma anche le prove, signor giudice, prove documentate, testimonianze irrepetibili, sa, irrepetibili di tutti i fatti spaventosi, su cui è edificata incrollabilmente, incrollabilmente, la mia fama di jettatore?"

    jdand "Voi?"
    jdand "Come?"
    jdand "Voi siete andato a dar le prove all'avvocato avversario?"

    chi "A Lorecchio. Sissignore"

    show jdand surprised
    jdand "Eh… Vi confesso che capisco anche meno di prima."

    chi "Meno?"
    chi "Lei non capisce niente"

    show jdand
    jdand "Scusate…"
    jdand "Siete andato a portare codeste prove contro di voi stesso all'avvocato avversario; perché?"
    jdand "Per rendere più sicura l'assoluzione di quei due?"
    jdand "E perché allora vi siete querelato?"

    chi "Ma in questa domanda appunto è la prova, signor giudice, che lei non capisce niente!"
    chi "Io mi sono querelato perché voglio il riconoscimento ufficiale della mia potenza."
    chi "Non capisce ancora?"
    chi "Voglio che sia ufficialmente riconosciuta questa mia potenza terribile, che è ormai l'unico mio capitale, signor giudice!"


    jdand "Ah, povero Chiàrchiaro, povero Chiàrchiaro mio, ora capisco!"
    jdand "Bel capitale, povero Chiàrchiaro!"
    jdand "E che te ne fai?"

    chi "Che me ne faccio?"
    chi "Come, che me ne faccio?"
    chi "Lei, caro signore, per esercitare codesta professione di giudice, anche così male come la esercita, mi dica un po', non ha dovuto prendere la laurea?"

    jdand "Eh sì, la laurea…"

    chi "E dunque!"
    chi "Voglio anch'io la mia patente. La patente di jettatore."
    chi "Con tanto di bollo. Bollo legale."
    chi "Jettatore patentato dal regio tribunale."

    jdand "E poi?"
    jdand "Che te ne farai?"

    chi "Che me ne farò?"
    chi "Ma dunque è proprio deficiente lei?"
    chi "Me lo metterò come titolo nei biglietti da visita!"
    chi "Ah, le par poco?"
    chi "La patente!"
    chi "Sarà la mia professione!"
    chi "Io sono stato assassinato, signor giudice!"
    chi "Sono un povero padre di famiglia. Lavoravo onestamente."
    chi "Mi hanno cacciato via e buttato in mezzo a una strada, perché jettatore!"
    chi "In mezzo a una strada, con la moglie paralitica, da tre anni in un fondo di letto, e con due ragazze, che se lei le vede, signor giudice, le strappano il cuore dalla pena che le fanno, belline tutte e due; ma nessuno vorrà più saperne, perché figlie mie, capisce?" 
    chi "E lo sa di che campiamo adesso tutt'e quattro?"
    chi "Del pane che si leva di bocca il mio figliuolo, che ha pure la sua famiglia, tre bambini!" 
    chi "E le pare che possa fare ancora a lungo, povero figlio mio, questo sacrificio per me?"
    chi "Signor giudice, non mi resta altro che di mettermi a fare la professione di jettatore!"

    jdand "Ma che ci guadagnerete?"

    chi "Che ci guadagnerò?"
    chi "Ora glielo spiego. Intanto, mi vede, mi sono combinato con questo vestito."
    chi "Faccio spavento!"
    chi "Questa barba… questi occhiali… "
    chi "Appena lei mi fa ottenere la patente, entro in campo!"
    chi "Lei dice, come?"
    chi "Me lo domanda, ripeto, perché è mio nemico!"

    jdand "Io?"
    jdand "Ma vi pare?"

    chi "Sissignore, lei!"
    chi "Perché s'ostina a non credere alla mia potenza!"
    chi "Ma per fortuna ci credono gli altri, sa?" 
    chi "Tutti, ci credono!"
    chi "Questa è la mia fortuna!"
    chi "Ci sono tante case da giuoco nel nostro paese!"
    chi "Basterà che io mi presenti."
    chi "Non ci sarà bisogno di dir niente."
    chi "Il tenutario della casa, i giocatori, mi pagheranno sottomano, per non avermi accanto e per farmene andar via!"
    chi "Mi metterò a ronzare come un moscone attorno a tutte le fabbriche; andrò a impostarmi ora davanti a una bottega, ora davanti a un'altra."
    chi "Là c'è un giojelliere?"
    
    show chi evilgrin
    chi "Davanti alla vetrina di quel giojelliere mi pianto lì, mi metto a squadrare la gente così, e chi vuole che entri più a comprare in quella bottega una gioja, o a guardare a quella vetrina?"
    chi "Verrà fuori il padrone, e mi metterà in mano tre, cinque lire per farmi scostare e impostare da sentinella davanti alla bottega del suo rivale."

    show chi
    chi "Capisce?" 
    chi "Sarà una specie di tassa che io d'ora in poi mi metterò a esigere!"
    
    jdand "La tassa dell'ignoranza!"

    show chi angry
    chi "Dell'ignoranza?"
    chi "Ma no, caro lei!"
    chi "La tassa della salute!"
    chi "Perché ho accumulato tanta bile e tanto odio, io, contro tutta questa schifosa umanità, che veramente credo, signor giudice, d'avere qua, in questi occhi, la potenza di far crollare dalle fondamenta un'intera città!"
    chi "Si tocchi! Si tocchi, perdio!"
    chi "Non vede?"
    chi "Lei è rimasto come una statua di sale!"

    show jdand surprised
    chi "Si alzi, via!"
    chi "E si metta a istruire questo processo che farà epoca, in modo che i due imputati siano assolti per inesistenza di reato; questo vorrà dire per me il riconoscimento ufficiale della mia professione di jettatore!
"
    jdand "La patente?"

    
    chi "La patente, sissignore!" with vpunch
    
    jdand "Ah, Dio!"
    jdand "Il cardellino!"
    show jdand desperate
    jdand "Il cardellino!" with hpunch
    jdand "Ah, Dio! È morto… è morto…"
    jdand "L'unico ricordo di mia madre…"
    jdand "Morto… morto…"

    show usc at offscreenleft
    show judge1 at offscreenleft
    show judge2 at offscreenleft
    show judge3 at offscreenleft
    
    pause 0.5

    show usc at left
    with move
    show judge3 at left
    with move
    show judge2 at left
    with move
    show judge1 at left
    with move

    three "Che è stato? Che è stato?" with hpunch

    jdand "Il vento… la vetrata… il cardellino…"

    show chi madcackles
    chi "Ma che vento! Che vetrata! Sono stato io!" 
    chi "Non voleva crederci e gliene ho dato la prova!"
    chi "Io! Io!" with hpunch
    chi "E come è morto quel cardellino, subito… "
    chi "…così, a uno a uno, morirete tutti!"

    three "Per l'anima vostra!" with hpunch
    three "Ti caschi la lingua! Dio, ajutaci!"
    three "Sono un padre di famiglia!"

    show chi evilgrin
    chi "E allora qua, subito, pagate la tassa!"
    chi "Tutti!"

    three "Sì, subito!"
    three "Ecco qua! Purché ve n'andiate!"
    three "Per carità di Dio!"

    show judge3 at offscreenleft
    with move
    show judge2 at offscreenleft
    with move
    show judge1 at offscreenleft
    with move
    show usc at offscreenleft
    with move

    hide judge1
    hide judge2
    hide judge3
    hide usc

    chi "Ha visto?"
    chi "E non ho ancora la patente!"
    chi "Istruisca il processo!"
    chi "Sono ricco! Sono ricco!" with hpunch

    show chi at offscreenleft
    with move
    hide chi

    # This ends the game.

    "" "..."

    scene bg black
    with dissolve

    return

