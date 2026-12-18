---
title: Að spyrja 5.179 skýrslur
author: Valtýr
date: '2026-12-07'
slug: ad-spyrja-5179-skyrslur
---

Mikið af því sem vitað er um náttúru Íslands stendur í skýrslum sem fáir lesa. Ég hef skrifað nokkrar þeirra sjálfur.

Á dögunum setti ég upp, með hjálp Claude, lítið forrit á tölvunni minni sem ég kalla Náttúrusafn. Þar er hægt að spyrja spurninga á venjulegu máli og fá svar með tilvísunum í rit og blaðsíðu. Svörin eiga eingöngu að byggja á skýrslunum, og ef ekkert finnst á safnið að segja það.

![Náttúrusafnið. Hægt er að velja í hvaða ritröðum er leitað, og spurningin bíður neðst.](natturusafn-hringormar.png)

Ég spurði til dæmis hvað hringormanefnd hefði verið. Svarið var að þetta var nefnd á vegum fiskvinnslunnar og útgerðarinnar, meðal annars Sölumiðstöðvar hraðfrystihúsanna, SÍF og LÍÚ, sem tók til starfa 1979. Hringormurinn í fiskinum var dýrt vandamál, og selir eru lokahýslar selormsins. Nefndin kostaði því rannsóknir á selum og hringormum, en hún borgaði líka fyrir selveiðar. Frá 1982 var greitt fyrir neðri kjálka af selum, síðar fyrir kjálka og þyngd og loks eingöngu eftir þyngd. Selskinn voru þá orðin óseljanleg og veiðarnar höfðu nánast lagst af.

Í starfsskýrslu Hafrannsóknastofnunar fyrir 1982 segir að „kjálkaveiðarnar“ hafi verið mjög gagnrýndar í fjölmiðlum og að þær hafi verið alfarið á ábyrgð nefndarinnar, án aðkomu stofnunarinnar. Sama ár fundust 17 kjálkaskorin kópahræ í Hvalseyjum á Mýrum, og greitt hafði verið fyrir rúmlega 4.000 selakjálka. Hverjir sátu í nefndinni og hvenær hún var lögð niður fann safnið ekki, og það sagði það.

### Texti verður að tölum

En hvernig finnur forrit svar við svona spurningu í 153 þúsund blaðsíðum? Hér fyrir neðan reyni ég að útskýra það.

Fyrst þurfti að ná í ritin og þau voru sótt af vefsíðum stofnananna. Þetta voru alls 5.179 rit, rúmlega 153 þúsund blaðsíður og um 25 GB af PDF-skjölum. Þau voru flokkuð í möppur eftir ritröðum, 26 talsins.

Næst var textinn lesinn úr skjölunum. Í flestum PDF-skjölum er textinn geymdur sem texti, ekki mynd, svo það má afrita hann eins og úr Word-skjali. Hverri síðu var svo skipt í búta, yfirleitt eina til þrjár efnisgreinar hvern, og úr urðu 262.064 bútar. Hver bútur er ein lína í töflu í gagnagrunni, svipað og lína í Excel-skjali: í einum dálki er textinn, í öðrum númer ritsins og í þeim þriðja blaðsíðan. Þaðan koma tilvísanirnar í svörunum. Bútur nr. 21.111 er til dæmis af 6. síðu í riti nr. 217 og byrjar svona: „Íslenski rjúpnastofninn er sveiflóttur, rís og hnígur og um 10 ár eru á milli toppa.“

### Tvær leiðir til að leita

Náttúrusafnið leitar í bútunum á tvo ólíka vegu. Sá fyrri er gamaldags orðaleit. Gagnagrunnurinn heldur skrá yfir hvert orð og í hvaða bútum það kemur fyrir, eins og atriðaorðaskrá aftast í bók. Þá þarf ekki að lesa alla bútana til að finna orð, heldur bara fletta upp í skránni. Það er einfalt, hratt og kostar nánast ekkert í vinnslu, og hentar vel fyrir latnesk tegundaheiti og örnefni. Gallinn er að orðaleitin kann ekki að beygja. Hún finnur „rjúpa“ en ekki „rjúpu“, nema leitað sé að *rjúp\** sem finnur allt sem byrjar á rjúp.

Seinni leiðin leitar eftir merkingu, og þar kemur gervigreindin inn. Hver bútur fór í gegnum mállíkan sem heitir bge-m3. Það skrifar engan texta heldur breytir bútnum í 1.024 tölur, svokallaðan vigur.

Til að skilja hvað þessar tölur eru má hugsa um hnit. Staður á korti er tvær tölur, lengd og breidd. Punktur inni í herbergi er þrjár: lengd, breidd og hæð. Vigur er punktur með 1.024 hnit. Það getur enginn séð fyrir sér 1.024 víddir, en stærðfræðin er sú sama og á kortinu, og það er hægt að mæla fjarlægðina milli tveggja punkta. Líkanið hefur lært af ógrynni texta á mörgum tungumálum að setja svipað efni á svipaðan stað. Engin ein tala þýðir „fugl“ eða „hafsbotn“; það er staðsetningin í heild sem skiptir máli.

Til að sjá þetta fyrir sér tók ég 400 búta úr safninu, 80 um hvert af fimm efnum, og þjappaði víddunum niður í tvær svo hægt væri að teikna þær. Bútarnir um lúpínu lenda saman, rjúpan sér og hvalirnir sér, þótt líkaninu hafi aldrei verið sagt um hvað bútarnir fjalla. Sum efnin skarast á myndinni, en það er að hluta til því að kenna að 1.024 víddum er þjappað í tvær.

![400 raunverulegir textabútar úr safninu, um fimm ólík efni.](vigrar-kort.png)

Ég prófaði líka að bera nokkrar setningar saman við „Rjúpum hefur fækkað mikið á Norðausturlandi“. Því hærri sem talan er, því nær eru punktarnir hvor öðrum:

| Setning | Líkindi |
|:--|--:|
| The ptarmigan population in northeast Iceland has declined. | 0,60 |
| Fálkinn lifir að mestu á rjúpu. | 0,59 |
| Stofnvísitala þorsks hækkaði milli ára. | 0,45 |
| Ársreikningur stofnunarinnar var samþykktur. | 0,34 |

Enska setningin á ekkert orð sameiginlegt með þeirri íslensku en lendir samt efst. Fálkinn er rétt á eftir, sem er líffræðilega skiljanlegt en sýnir líka að líkanið mælir hvort textar fjalla um svipað efni, ekki hvort þeir segja það sama.

### Net á milli vigra

Þegar spurning berst fær hún sinn eigin vigur, og þá þarf að finna bútana sem eru næstir henni. Það væri hægt að mæla fjarlægðina í alla 262 þúsund, en gagnagrunnurinn styttir sér leið með neti. Þegar nýr bútur bætist við er hann tengdur við nokkra nágranna sína, og úr verður net í nokkrum lögum. Í efsta laginu eru fáir bútar og langt á milli, eins og þjóðvegir. Í neðsta laginu eru allir bútarnir, hver tengdur sínum næstu nágrönnum, eins og húsagötur. Leitin byrjar efst, fer alltaf til þess nágranna sem er nær spurningunni og fer niður um lag þegar hún kemst ekki nær. Aðferðin heitir HNSW. Hún lofar ekki að finna allra næsta bútinn en fer nærri um það, og leitin tekur innan við sekúndu.

![Einfölduð mynd af netinu. Rauða línan er leiðin sem leitin fer.](vigrar-net.png)

Claude fær bæði verkfærin, orðaleitina og merkingarleitina. Það leitar yfirleitt nokkrum sinnum, les síðurnar sem lofa góðu og skrifar svo svarið.

### Þrír dagar og sex kjarnar

Frá fyrstu línu þar til allt var komið inn liðu rúmir þrír dagar. Mest af þeim tíma fór í vigrana. Tölvan mín er með sex kjarna örgjörva frá 2019 og ekkert skjákort sem nýtist í þetta, og hún réð við 1,5 til 1,7 búta á sekúndu. Það gera um 44 klukkustundir af reikningi. Gagnagrunnurinn er núna um 4,5 GB og þar af er tenginetið tæp tvö.

Þetta er ekki gallalaust. Líkanið var stillt á að lesa í mesta lagi 512 orðhluta í einu, og um sjötti hver bútur er lengri en það. Endirinn á þeim er því ekki með í vigrinum og finnst bara með orðaleitinni.

### Til hvers?

Ég setti Náttúrusafnið upp fyrst og fremst svo að við á náttúrustofunni (NNV) gætum leitað í safninu. Þegar maður skrifar skýrslu eða umsögn þarf að finna heimildir, og oft er það sem maður leitar að grafið í gömlu fjölriti sem fáir vita af. Samstarfsfólk mitt hefur líka aðgang að því.

Svörin þarf auðvitað að sannreyna, eins og allt sem gervigreind skrifar. Maður gleypir ekkert hrátt. Kosturinn hér er að hver tilvísun er tengill. Skýrslurnar eru geymdar á tölvunni, og þegar smellt er á tilvísun opnast skjalið á blaðsíðunni sem vísað er í. Þá tekur bara nokkrar sekúndur að sjá hvort skýrslan segir það sem svarið heldur fram, eða hvort eitthvað hefur skolast til.
