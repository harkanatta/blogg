---
title: „Gerðu kort af Norðurlandi vestra“
author: Valtýr
date: '2026-11-03'
slug: gerdu-kort-af-nordurlandi-vestra
---

Það er hægt að biðja mállíkan um landakort með einni setningu, til dæmis þeirri sem er í titlinum. Ég bjóst við einhverjum hryllingi en fékk þetta:

![Kort sem Claude teiknaði eftir fyrirmælunum „gerðu kort af norðurlandi vestra“.](einfalt.jpg)

Þetta er flottara en ég átti von á. Skýringin er að Claude teiknar ekki myndina sjálft heldur skrifar forrit sem teiknar hana. Svo skoðar það útkomuna og lagar það sem fer illa, til dæmis staðaheiti sem rekast á strandlínuna.

En hvaðan kom strandlínan? Claude reyndi að sækja gögn í OpenStreetMap en komst ekki á netið í þetta skiptið. Þá skrifaði það strandlínuna beint inn í forritið sem 51 hnitapar, eftir minni. Mállíkön eru þjálfuð á gríðarlegu magni texta og þar eru hnit út um allt: staðsetning bæja á Wikipediu, landfræðileg gögn í forritskóða og svo framvegis. Claude hefur aldrei skoðað kort eins og við gerum, en úr öllum þessum tölum hefur það fengið nokkuð góða hugmynd um hvar ströndin liggur. Hvaðan nákvæmlega veit enginn.

### Hvað er að kortinu?

Ef maður lítur snöggt á kortið er það þokkalegt. Borið saman við gögnin sem koma við sögu hér á eftir er þó ýmislegt að. Strandlínan sleppur, henni skeikar oftast um kílómetra eða svo og mest um fjóra. Annað er verra:

- **Þverárfjallsvegur er ekki á kortinu.** Samkvæmt því þarf að aka um Varmahlíð til að komast frá Skagaströnd á Sauðárkrók.
- **Vötnin eru skrýtin.** Hópið er meira en helmingi of lítið og um fimm kílómetrum of vestarlega, og austan við það er nafnlaust stöðuvatn, margfalt stærra en nokkurt vatn sem er þar í raun.
- **Kjalveg vantar** og hvergi sést í fjöll.

Neðst á kortinu stendur: „Einfaldað yfirlitskort: strandlína, mörk, ár og vegir eru áætluð. Ekki til rötunar.“ Það er dálítið gervigreindarleg setning, beint úr ensku „not for navigation“. Þar stendur ekki hvað er rangt, enda er kortið ekki til að fara eftir. En sá sem þekkir ekki svæðið hefur enga ástæðu til að efast, því kortið er snyrtilegt og lítur fagmannlega út.

### Kort eftir nákvæmum fyrirmælum

Þetta kort gerði Claude líka í R, en þá var ég búinn að segja hvaða gögn ætti að nota og hvað ætti að sjást:

![Norðurland vestra, séð úr suðri. Gula línan afmarkar svæðið.](kort.jpg)

Fyrirmælin voru í stuttu máli þessi:

- Notaðu R-pakkann [rayshader](https://www.rayshader.com/) og farðu eftir sýnidæmunum þar.
- Leggðu gervitunglamynd ofan á landslagið. (Ég eyddi smá tíma í að finna mynd sem mátti nota og valdi MODIS-mynd frá NASA, tekna 8. september.)
- Sæktu vatnafar og samgöngur úr IS 50V-kortagrunninum í GIS-möppunni á tölvunni minni, og líka lögregluumdæmið Norðurland vestra.
- Klipptu kortið þannig að það sjáist í Hofsjökul og Vestfirði, svo að fólk sem þekkir Ísland en ekki endilega Norðurland vestra átti sig á hvar þetta er.
- Flokkaðu vegi og vatnsföll eftir stærð. Fjallvegir eiga ekki að líta út eins og þjóðvegir.

Ég gerði einu sinni rayshader-kort sjálfur, í skýrslu um örplast árið 2019, og fannst ótrúlega gaman að sjá línurnar elta landslagið. En það var flókið, og kortin verða dálítið kómísk þegar fjöllin teygja sig langt upp í loftið. Það má auðvitað draga úr hækkuninni, en þá fer svolítið tilgangurinn. Ætli maður að sýna eitt lítið fjall í þrívídd þarf annaðhvort mjög góð gögn, eða sætta sig við klassískt útlit og reyna ekki að hafa þetta raunverulegt.

Hér vildi ég bara sýna hvað þetta er orðið auðvelt. Ef maður hefur gert þetta áður og veit hvaða gögn maður vill, er hægt að gera þennan flókna hlut án þess að skrifa staf af kóða. Ég prófaði líka að hafa örnefni en nennti ekki að segja Claude neitt til um þau, svo þeim var sleppt.

### Flugferðin

Hreyfimyndir eru skemmtilegur fítus í rayshader. Ég lýsti leiðinni nokkurn veginn svona: byrjaðu hátt yfir í suðvestri og láttu kortið snúast eins og plötu á plötuspilara, lækkaðu flugið við Vatnsnes svo að Vatnsnes, Skagi og Tröllaskagi sjáist vel, og hækkaðu það aftur í suðaustri.

![Flogið hringinn um Norðurland vestra.](flug.webp)

Landslagið er dálítið kómískt, en þegar farið er nær er gaman að sjá vegina hverfa bak við fjöllin. Þetta er alveg þess virði að fikta í. Tyler Morgan-Wall, sem skrifaði [rayshader](https://github.com/tylermorganwall/rayshader), er enn að og nýjasta útgáfan kom í júlí. Helvíti vel gert hjá honum.
