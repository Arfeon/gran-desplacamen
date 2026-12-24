# El Gran Desplaçament — Direcció del joc

> **Si tothom segueix el consell de reinventar-se, qui ens donarà feina quan acabem el curs?**

Aquest document recull la mirada que vull preservar en passar de la consola a un minijoc web a **humanforged.dev**. El manifest és el punt de partida. Les mecàniques i les escenes són propostes per posar-lo a prova, no una descripció de funcionalitats ja implementades.

## Per què faig aquest joc

Em fa por dedicar anys a aprendre una professió i que, quan per fi en pugui viure, em diguin que m'he equivocat de camí. Però encara em fa més por que la resposta sigui tornar a començar, una vegada i una altra, sempre a càrrec meu.

Recordo la promesa que si anàvem a la universitat tindríem futur. Després calia aprendre a programar. Després, formar-se en robòtica. Ara sento que potser val més deixar la tecnologia i aprendre un ofici manual. Em pregunto què passarà quan tota una generació d'estudiants i milers de persones que acaben de perdre la feina rebin el mateix consell alhora.

Un barri necessita llauners i fusters. També hi ha un límit a les aixetes que s'espatllen, als mobles que es compren i als diners que les famílies poden gastar. I si la gent del barri perd el sou, potser aquella cuina que volia reformar haurà d'esperar.

M'indigna que a qui perd la feina se li exigeixi un pla de futur, mentre que a qui decideix eliminar-la li pugui bastar un bon trimestre. Em costa creure en la promesa d'un món on els diners ja no importaran quan els qui la fan continuen acumulant patrimoni i comprant protecció privada davant dels mateixos riscos que minimitzen en públic.

Vull convertir aquesta ansietat en una experiència que pugui compartir. Que, per un moment, algú altre senti què vol dir **haver fet tot el que li demanaven i continuar sense poder fer plans**.

## Qui té poder i qui assumeix el risc

Mantindrem els dos punts de vista del joc de consola, la direcció empresarial i el Govern, i els seus dotze torns. El tercer punt de vista serà el carrer. La gent que hi viu no té cap botó al consell d'administració, però pot organitzar-se, negociar, fer vaga i canviar les opcions de qui governa.

| Qui decideix | Què pot anunciar avui | Què hem de poder veure més endavant |
|---|---|---|
| Direcció empresarial | Més producció amb menys costos | Qui es queda l'estalvi i què passa amb els sous, les hores i els llocs de treball |
| Govern | Milers de places de formació | Quantes persones troben feina de l'ofici après i quantes en poden viure |
| Treballadors organitzats | Una proposta per repartir les hores | Qui conserva la feina, qui cedeix marge i a qui deixa fora l'acord |

El jugador ha de poder **no regular**. En aquest cas, el calendari d'automatització de les empreses continua. El cost polític pot arribar més tard, quan les persones afectades ja han esgotat els estalvis.

També ha de poder protegir llocs de treball, negociar una reducció de jornada sense retallada salarial o condicionar els ajuts públics. Si totes les polítiques porten al mateix desastre, el joc acaba dient que el poder tampoc no podia fer-hi res. Vull que es vegi quan hi havia una alternativa, quant costava i qui va decidir descartar-la.

## La mecànica central: arribar tard al futur

La reconversió pot funcionar per a una persona i fallar com a resposta col·lectiva. Perquè el jugador ho descobreixi, ha de passar temps entre **triar una formació** i **sortir a buscar feina**.

1. **Apareix una oportunitat.** Falten professionals en un ofici. Els primers que s'hi incorporen troben feina i expliquen que els ha anat bé.
2. **L'èxit es converteix en consell general.** El Govern subvenciona cursos. S'hi apunten tant persones desplaçades com joves que encara no han triat carrera.
3. **La formació triga.** Mentre estudien, canvien les comandes, els preus i les necessitats del barri. Qui es forma també ha de pagar el lloguer.
4. **Arriben diverses promocions alhora.** Si falten encàrrecs, els nous professionals competeixen entre ells i amb els que ja hi treballaven. Poden baixar les tarifes i les hores facturades abans que pugi l'atur.
5. **El problema torna a circular.** Amb menys ingressos, les famílies ajornen compres i reparacions. Un altre sector perd clients. Algú anuncia el pròxim ofici amb futur.

La saturació ha de sortir de la relació entre persones, temps i demanda. Si hi ha prou feina, la reconversió ha de poder sortir bé.

### Una escena per al primer prototip

*Exemple fictici per provar el joc. Les xifres no són una previsió del mercat laboral.*

Al barri hi ha feina per a **100 llauners a jornada completa** i n'hi treballen 80. La primera promoció de 20 troba feina. El Govern en fa campanya: «Inserció laboral del 100 %».

Dos torns després es graduen 60 persones més. Ara hi ha 160 professionals per a 100 jornades. Si es repartissin tota la feina a parts iguals, cadascú facturaria només el 62,5 % d'una jornada. Si els tallers consolidats retenen la clientela, alguns nouvinguts es poden quedar sense cap encàrrec.

El titular del primer curs continua sent cert. **El que ha canviat és el futur de qui se'l va creure.**

## Com es llegeix la ciutat

Vista isomètrica en *pixel art*, amb carrers mediterranis, persianes, balcons, tallers i places. La ciutat ocupa el centre de la pantalla. Al lateral, la decisió del torn i els indicadors. El jugador ha de poder reconèixer el mateix carrer abans i després d'una decisió.

| Capa del mapa | Què hi veiem | Què descobrim en seleccionar un edifici |
|---|---|---|
| Oficis | Nous rètols de fusteries i tallers de llauneria; furgonetes que es queden aparcades | Professionals en actiu, persones en formació, encàrrecs i hores pagades |
| Educació | Aules de programació que es buiden i cues per entrar als cursos d'oficis | Quan acabarà cada promoció i quantes places hi havia quan es va matricular |
| Renda i consum | Comerços que abaixen la persiana, reformes aturades i pisos que es buiden | Com ha canviat la renda del barri i quines feines han perdut demanda |
| Poder | Seus corporatives ampliades, recintes privats amb vigilància i serveis públics amb cues | On han anat els guanys de productivitat i què s'ha finançat amb diners públics |

En seleccionar un ofici, el mapa ha de permetre seguir-ne les connexions. Per exemple: **automatització d'una oficina → menys sous al barri → menys reformes → menys encàrrecs de fusteria**. Així es pot perdre feina sense que cap robot hagi après a fer un armari.

## Com volem que se senti

Al principi hi ha d'haver esperança. Si el primer curs funciona, té sentit ampliar-lo. L'angoixa arriba quan el jugador veu la següent promoció a punt de graduar-se i sap que no hi haurà prou feina. Encara pot intervenir, però ja no pot tornar a ningú el temps invertit.

Seguirem algunes persones al llarg de la partida. Per exemple, la Laia, antiga programadora, pot passar de l'atur a la formació i després constar com a autònoma. L'indicador d'atur millora. Quan cliquem la seva furgoneta, llegim:

> «Aquesta setmana tinc dues visites. Una és per fer un pressupost.»

Els comunicats institucionals i les veus del barri conviuran a la mateixa pantalla. Farem servir personatges, empreses i titulars ficticis. La crítica es construirà amb el contrast entre el que prometen, el que decideixen i el que es poden permetre.

## Quan s'acaba la partida

Al torn dotze, tornarem al carrer del primer torn. Al costat dels resultats empresarials i del balanç del Govern, veurem quantes persones viuen de la seva feina, quantes s'han hagut de formar més d'una vegada i qui s'ha quedat els guanys de l'automatització.

La primera versió web pot començar amb un barri, una empresa, una escola d'oficis i dues promocions. La prova serà jugar-hi dues vegades: primer ampliant els cursos i després canviant també com es reparteix la feina. Si podem explicar per què la vida de la Laia ha canviat entre les dues partides mirant el carrer i les decisions preses, tindrem la base del joc.

**La pregunta final no és «T'has adaptat prou?». És «Qui ha pogut decidir com ens adaptem i qui n'ha pagat el preu?»**
