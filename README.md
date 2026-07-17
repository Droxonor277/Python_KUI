# B3B33KUI – Kybernetika a umělá inteligence

Tento repozitář obsahuje zdrojové kódy a řešení praktických programovacích úloh z předmětu **B3B33KUI – Kybernetika a umělá inteligence** na Fakultě elektrotechnické ČVUT.

Úlohy jsou implementovány převážně v jazyce **Python** a zaměřují se na základní algoritmy umělé inteligence, rozhodování, prohledávání stavového prostoru a strojové učení.

## Obsah repozitáře

### Řešitelnost N-puzzle

Implementace algoritmu, který určuje, zda je zadané rozložení hlavolamu N-puzzle řešitelné. Řešení pracuje s hracími plochami o velikosti 3 × 3 a 4 × 4 a vyhodnocuje uspořádání jednotlivých dlaždic.

### Prohledávání stavového prostoru

Agent hledající nejlevnější cestu mezi počátečním a cílovým stavem v prostředí bludiště. Řešení zohledňuje rozdílné ceny přechodů, používá vhodné datové struktury pro správu otevřených stavů a rekonstruuje výslednou cestu.

Úloha demonstruje principy:

* prohledávání grafů,
* úplnosti a optimality algoritmů,
* heuristického vyhledávání,
* práce s prioritní frontou,
* vyhodnocování ceny nalezené cesty.

### Reversi

Implementace automatického hráče deskové hry Reversi. Agent vyhodnocuje možné tahy, simuluje další vývoj hry a vybírá tah podle herní strategie a heuristického ohodnocení hrací desky.

Řešení procvičuje:

* adversariální prohledávání,
* algoritmus minimax,
* prořezávání herního stromu,
* heuristické ohodnocení stavů,
* rozhodování v časově omezeném prostředí.

### Markovské rozhodovací procesy

Řešení sekvenčního rozhodování za neurčitosti pomocí Markovského rozhodovacího procesu. Program vytváří optimální politiku pro jednotlivé stavy prostředí.

Implementovány jsou zejména algoritmy:

* **Value Iteration**,
* **Policy Iteration**,
* výpočet hodnot stavů,
* výběr optimálních akcí,
* práce s odměnami a diskontním faktorem.

### Posilované učení

Agent se učí vhodnou strategii průchodem neznámého prostředí a na základě získaných odměn postupně sestavuje výslednou politiku.

Kód se zaměřuje na:

* interakci agenta s prostředím,
* průzkum a využívání známých akcí,
* aktualizaci hodnot stavů a akcí,
* práci s tabulkou Q-hodnot,
* maximalizaci očekávaného součtu odměn.

### Klasifikace ručně psaných znaků

Implementace klasifikátorů pro rozpoznávání písmen a číslic z malých šedotónových obrázků.

Součástí řešení jsou:

* načítání obrazových dat ve formátu PNG,
* načítání skutečných tříd ze souborů DSV,
* převod obrázků na numerické vektory,
* výpočet vzdálenosti mezi obrázky,
* klasifikátor **k nejbližších sousedů**,
* **naivní bayesovský klasifikátor**,
* export výsledků klasifikace,
* vyhodnocení chybovosti a matice záměn.

Program lze ovládat prostřednictvím argumentů příkazové řádky a umožňuje zvolit použitý klasifikační algoritmus i jeho parametry.

### Výběr optimálního klasifikátoru

Analýza výsledků několika binárních klasifikátorů a výběr nejvhodnějšího klasifikátoru i jeho rozhodovacího parametru.

Řešení využívá metriky a nástroje, jako jsou:

* senzitivita a specificita,
* falešně pozitivní a falešně negativní výsledky,
* matice záměn,
* ROC křivka,
* výběr vhodného rozhodovacího prahu,
* porovnávání klasifikátorů podle požadavků konkrétní aplikace.

## Použité technologie

* Python 3
* NumPy
* Pillow
* Gym
* Matplotlib
* prostředí Kuimaze

## Poznámka

Repozitář obsahuje studentská řešení vytvořená v rámci předmětu. Kódy slouží především ke studijním, demonstračním a archivním účelům.
