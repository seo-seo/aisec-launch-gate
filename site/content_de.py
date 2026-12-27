# -*- coding: utf-8 -*-
"""German copy for aisec.viviai.com (/de/).

Not a literal translation of the English edition: same theses, same numbers,
same links to the control set, written as German prose.
"""

DE = {
    "html_lang": "de",
    "hreflang": "de",
    "switch_label": "DE",
    "switch_title": "Deutsch",
    "brand_sub": "Pre-Launch-Review",
    "skip": "Zum Inhalt springen",
    "nav": [
        ("index", "Überblick"),
        ("gate", "Selbstprüfung"),
        ("checklist", "100 Kontrollen"),
        ("method", "Methode"),
        ("review", "Review"),
        ("notes", "Notizen"),
        ("updates", "Änderungen"),
    ],
    "gate_ui": {
        "pass": "Erfüllt",
        "fail": "Nicht erfüllt",
        "na": "Nicht zutreffend",
        "evidence": "Beleg: Datei:Zeile / Testname / Log-Referenz",
        "export": "Bericht exportieren",
        "reset": "Zurücksetzen",
        "group_aria": "Bewertung",
        "start": "Nicht begonnen",
        "col_id": "ID",
        "col_control": "Kontrolle",
        "col_crit": "Erfüllungskriterium",
        "col_level": "Stufe",
        "col_map": "Framework",
    },
    "updates_label": "Änderungen",
    "updates": [
        ("2026-12-27", "Deutsche Ausgabe: alle 100 Kontrollen übersetzt, hreflang für zh, en und de"),
        ("2026-12-26", "Neue Seite: /review/, das Gate an einem echten Release mit Menschen"),
        ("2026-12-26", "IndexNow aktiv: 20 URLs direkt an Bing und andere statt abwarten"),
        ("2026-12-26", "Text und Layout neu geschrieben: Vorlagenstimme raus, Einstieg in jeder Domäne"),
        ("2026-12-24", "Englische Ausgabe live: 100 Kontrollen übersetzt, hreflang zwischen /en/ und der chinesischen Seite"),
        ("2026-12-24", "Drei Notizen veröffentlicht: zwei Gates, konfiguriert ist nicht geprüft, Evals beantworten Donnerstag nicht"),
        ("2026-12-21", "v0.1.0: 100 Kontrollen, 9 Auditrollen, 2 Playbooks, Freigabeblatt"),
        ("2026-12-21", "Selbstprüfung im Browser: alle 100 bewerten, Markdown-Blatt exportieren"),
    ],
    "index": {
        "title": "AI Launch Gate: 100 Kontrollen vor dem Launch eines KI-Features",
        "desc": "100 Kontrollen, die sich mit Ja oder Nein beantworten lassen, neun Prüfrollen ohne Überschneidung und ein Freigabeblatt mit Namen darauf. Läuft im Browser, kein Login, kein Upload, Export als Markdown.",
        "body": """<div class="tile"><div class="wrap">
  <div class="hero">
    <h1>Was vor dem Launch gefragt werden muss</h1>
    <p class="lede">{{TOTAL}} Kontrollen, jede so formuliert, dass die Antwort ja oder nein ist. Neun Prüfrollen, zwei Playbooks für zwei Zeitpunkte, ein Blatt, das Sie unterschreiben.</p>
    <p class="cta-row">
      <a class="btn" href="/de/gate/">Selbstprüfung starten</a>
      <a class="btn ghost" href="/de/checklist/">Die {{TOTAL}} Kontrollen</a>
    </p>
    <p class="fine">Kein Konto, kein Upload, Export als Markdown. Das Urteil hängt an einer Version: neues Modell oder neuer Prompt, und Sie laufen sie erneut.</p>
    {{SHEET}}
    {{STATS}}
  </div>
</div></div>
<section class="tile tile-band"><div class="wrap">
  <div class="tile-head"><h2>Neun Domänen, Einstieg beliebig</h2></div>
  {{DOMAINS}}
  <p class="u-mt-5 u-ink2">Beim ersten Durchlauf Domäne 1 (Injection) und Domäne 9 (Evaluation) zuerst. Probleme dort zeigen sich eher nach dem Launch als davor.</p>
</div></section>
<section class="tile tile-dark"><div class="wrap">
  <div class="tile-head"><h2>Warum es dieses Blatt gibt</h2></div>
  <div class="cols-2">
    <p>Teams mit KI-Features haben inzwischen ein Eval-Set. Evals sagen, wie gut das Modell die Aufgabe löst. Sie sagen nicht, ob dieser Stand morgen zu Kunden darf.</p>
    <p>Das hier ist, was wir zwei Monate lang für Pre-Launch-Reviews der eigenen Produkte benutzt haben: die Kontrollen, die Rollen-Prompts, zwei Playbooks, das Freigabeblatt. Die Frage, die Auditoren am häufigsten stellen, soll eine Antwort in einer Datei haben und nicht im Gedächtnis von vier Leuten.</p>
  </div>
  <div class="cols-2 u-mt-5">
    <p>Es ersetzt kein Scanning. promptfoo, garak, PyRIT und SAST laufen weiter; einige Kontrollen setzen das voraus und fragen, was Sie aufgrund der Ergebnisse geändert haben.</p>
    <p>Es ist auch kein Compliance-Zertifikat. Wer hier besteht, ist mit nichts konform und hat keine Zertifizierung. Nur defensive Prüfung: keine Exploits, keine PoCs, keine Umgehungsrezepte.</p>
  </div>
  <p class="u-mt-5"><a href="/de/method/">Warum ein Gate und keine weitere Checkliste</a></p>
</div></section>
<section class="tile"><div class="wrap">
  <div class="tile-head"><h2>Wie ein Gate abläuft</h2></div>
  <ol class="steps">
    <li><strong>Form benennen</strong><p>Tool-Aufrufe? MCP? RAG und Gedächtnis? Mehrere Mandanten? Die Antworten wählen die Formvarianten aus.</p></li>
    <li><strong>Datenfluss zeichnen</strong><p>Eingabe, Modell, Tools, Senken. Jeder Knoten bekommt Identität, Recht, Voreinstellung und Prüfschritt.</p></li>
    <li><strong>Kontrolle für Kontrolle bewerten</strong><p>Erfüllt, nicht erfüllt oder nicht zutreffend, jeweils mit Beleg. Konfiguriert ist nicht geprüft.</p></li>
    <li><strong>Stufe zuordnen</strong><p>Jedes offene P0 ist ein No-Go. P0 und P1 geschlossen und P2 mit Eigentümer und Datum ist ein GO.</p></li>
    <li><strong>Unterschreiben und ablegen</strong><p>Das Blatt geht mit dem Release: wer unterschrieben hat, was noch offen ist.</p></li>
    <li><strong>Bei Änderung erneut laufen</strong><p>Ein Gate deckt eine Version ab, nicht ein Produkt.</p></li>
  </ol>
</div></section>
<section class="tile tile-band"><div class="wrap">
  <div class="tile-head"><h2>Zuletzt geschrieben</h2></div>
  <ul class="note-list">
    <li><a href="/de/notes/two-gates/"><strong>Eine Woche vor dem Launch prüfen</strong><span class="u-meta">2026-12-24, 6 Min.</span></a></li>
    <li><a href="/de/notes/configured-is-not-verified/"><strong>Drei Arten, wie eine Kontrolle erfüllt aussieht und es nicht ist</strong><span class="u-meta">2026-12-24, 5 Min.</span></a></li>
    <li><a href="/de/notes/evals-dont-answer-thursday/"><strong>Was Evals, Scanner, Gateways und Gates jeweils abdecken</strong><span class="u-meta">2026-12-24, 5 Min.</span></a></li>
  </ul>
  <p class="u-mt-5"><a href="/de/notes/">Alle Notizen</a></p>
</div></section>""",
    },
    "gate": {
        "meta": ["v{{VERSION}}", "100 Kontrollen", "9 Domänen", "rechnet im Browser"],
        "title": "Selbstprüfung: 100 Kontrollen, kein Login",
        "desc": "Alle 100 Kontrollen im Browser bewerten, ein laufendes GO/NO-GO erhalten und ein Markdown-Blatt exportieren. Alles bleibt lokal: kein Konto, kein Upload.",
        "h1": "Das Gate über {{TOTAL}} Kontrollen",
        "lede": "Läuft vollständig im Browser: kein Login, keine Anfragen, serverseitig nichts gespeichert. Das Urteil aktualisiert sich live und lässt sich als Markdown exportieren, das Sie in Ihr eigenes Blatt kleben.",
    },
    "checklist": {
        "meta": ["v{{VERSION}}", "9 Domänen", "CC BY 4.0"],
        "title": "100 Kontrollen vor dem Launch (9 Domänen, mit Stufe und Framework-Zuordnung)",
        "desc": "100 Kontrollen vor dem Launch in 9 Domänen: Prompt-Injection, Agenten und Tool-Rechte, Gedächtnis und RAG, MCP, Lieferkette, Anwendung und Ausgabe, Kosten, Beobachtbarkeit, Evaluation. Jede mit Stufe P0 bis P3 und Zuordnung zu OWASP und NIST.",
        "h1": "Die 100 Kernkontrollen",
        "lede": "Neun Domänen, jede Kontrolle mit Standardstufe und Framework-Zuordnung. Ein Klick auf die ID springt zum passenden Punkt in der Selbstprüfung. Der ganze Satz steht unter CC BY 4.0. Kopieren Sie ihn in Ihr Repository.",
        "cta": "Selbstprüfung starten",
    },
    "method": {
        "title": "Warum ein Gate und keine Checkliste | AI Launch Gate",
        "desc": "Was KI-Teams fehlt, ist nicht noch eine Sicherheitsliste, sondern eine Launch-Entscheidung, die jemand mit Belegen unterschreibt und die sich wiederholen lässt. Warum es zwei Gates gibt und warum konfiguriert nicht geprüft ist.",
        "h1": "Warum ein Gate und keine Checkliste",
        "body": """<h2>1. Es fehlt die Entscheidung, nicht die Liste</h2>
<p>Zwischen 2024 und 2026 haben KI-Teams zwei Dinge nachgerüstet: Evaluation und Guardrails. Evaluation beantwortet, ob das Modell die Aufgabe gut löst. Guardrails beantworten, ob diese Eingabe blockiert werden soll.</p>
<p>Eine Ebene fehlt weiterhin: zwischen „das Modell liefert" und „dieses Feature darf zu Kunden" liegt eine Entscheidung: wer sie getroffen hat, auf welcher Grundlage, und was offen bleibt.</p>
<p>Was fehlt, ist ein Dokument. Ein Team kann dreitausend Eval-Fälle laufen lassen, eine Firewall davorhängen und trotzdem nichts in der Ablage haben, das beantwortet, wer das Release freigegeben hat.</p>

<h2>2. Zwei Gates, nicht eines</h2>
<p>Der Einwand, Sicherheitsprüfung als Launch-Gate sei bereits zu spät, stimmt, solange es nur ein Gate gibt.</p>
<p>Deshalb zwei:</p>
<ul>
  <li><strong>Gate A (vor dem Bau)</strong>, bevor das PRD einfriert. Es fragt, ob diese Form ein Risiko trägt, das wir nicht wegdesignen können. Änderungen am Entwurf sind hier am billigsten.</li>
  <li><strong>Gate B (vor dem Launch)</strong>, vor dem Release. Es fragt, ob diese Version Belege hat. Fehlen sie, ist die Antwort, die Fähigkeit abzuschalten, nicht, mit Risiko auszuliefern.</li>
</ul>
<p>Beide nutzen denselben Kontrollsatz; nur Zeitpunkt und Toleranz unterscheiden sich. Ein Team, das nur B fährt, entdeckt Designprobleme bei B und muss dann zwischen Termin und Risiko wählen. <a href="/de/notes/two-gates/">Diese Trennung ist das Thema einer eigenen Notiz</a>.</p>

<h2>3. Warum „konfiguriert" nicht „geprüft" ist</h2>
<p>Drei falsche Häkchen erklären den größten Teil:</p>
<ul>
  <li>„Das Modell hat im Test abgelehnt" gilt als Kontrolle. Das ist eine Stichprobe, keine Kontrolle.</li>
  <li>„Der Eval-Score ist hoch" gilt als Sicherheitssignal. Im Eval-Set sitzt kein Angreifer.</li>
  <li>„Wir haben das schon geprüft" gilt als dauerhaft. Freigegeben war diese Konfiguration, nicht dieses Produkt.</li>
</ul>
<p>Deshalb muss jeder Punkt auf einen Beleg fallen: eine Codestelle, ein reproduzierbarer Test, ein Laufzeit-Log oder eine benannte Person.</p>

<h2>4. Wie es zu den Standards steht</h2>
<p>OWASP LLM Top 10, Agentic ASI, die MCP-Sicherheitshinweise, MITRE ATLAS und NIST AI RMF sagen, welche Risikoklassen es gibt. Ein Gate deckt ab, was diese Standards offenlassen: <strong>wer prüft, wann, gegen welchen Beleg, und wer unterschreibt</strong>.</p>
<p>Lesen Sie die Standards, wenn Sie die Taxonomie brauchen. Wenn Donnerstag ausgeliefert wird, nehmen Sie das hier.</p>

<h2>5. Wie es aktuell bleibt</h2>
<p>Hinter der Checkliste läuft eine tägliche Vorfall-Pipeline: jedes öffentliche KI-, Agenten- oder MCP-Ereignis wird zu einem Muster abstrahiert (Eintrittspunkt, Recht, Voreinstellung, Vertrauensgrenze, Datenfluss) und gegen die Liste gehalten, um zu entscheiden, ob eine bestehende Kontrolle es abdeckt oder eine neue nötig ist. Eine neue Kontrolle braucht eine zweite unabhängige Quelle, bevor sie eine Nummer bekommt, damit aus einem Einzelfall keine Regel wird.</p>
<p>Die Versionsnummer gehört zur Prüfung: schreiben Sie „geprüft gegen v0.1.0", damit die nächste Leserin weiß, auf welchem Kontrollsatz Ihr Urteil steht.</p>""",
    },
    "notes_index": {
        "title": "Notizen | AI Launch Gate",
        "desc": "Texte zur Prüfung vor dem Launch: wann die zwei Gates laufen, die drei falschen Häkchen und wie Evals und Gates die Arbeit teilen.",
        "h1": "Notizen",
        "lede": "Warum es so gebaut ist, nicht nur was zu tun ist. Jede Aussage hängt an einer nummerierten Kontrolle.",
    },
    "review": {
        "title": "Launch-Review mit Menschen | AI Launch Gate",
        "desc": "Dieses Gate an einem echten Release laufen lassen: eine zweistündige Sitzung, ein Freigabeblatt mit Namen und eine schriftliche Schlussfolgerung, die Sie innerhalb einer Woche in die Due Diligence legen können. Kein Pentest, keine Compliance-Zertifizierung.",
        "h1": "An einem echten Release laufen lassen",
        "body": """<p class="lede">Die Checkliste ist für die Selbstprüfung. Wenn das Gate an einem konkreten Release tatsächlich laufen soll, mit jemandem, der für das Urteil geradesteht, machen wir das.</p>

<h2>Was passiert</h2>
<ul>
  <li>Wir lesen zuerst PRD und Datenflussdiagramm und entscheiden, welche Formvarianten diese Form braucht</li>
  <li>Eine zweistündige Sitzung mit vier der neun Rollen, ausgewählt nach Ihrer Form: Architektur, Offensive, Produkt, Evaluation</li>
  <li>Jede Kontrolle bekommt ein Urteil: erfüllt, nicht erfüllt, nicht zutreffend. Zu jedem „nicht erfüllt" gehören Folge und Korrekturtiefe</li>
  <li>Sie bekommen ein Freigabeblatt: was offen ist, wer es verantwortet, wann es schließt. Die Unterschriftszeilen sind für Ihre Leute</li>
  <li>Innerhalb einer Woche eine schriftliche Schlussfolgerung, die Sie der Due Diligence vorlegen können</li>
</ul>

<h2>Was nicht passiert</h2>
<ul>
  <li>Kein Pentest und kein Scanning. Diese Arbeit hat eigene Werkzeuge und Leute; mehrere Kontrollen setzen voraus, dass Sie sie schon fahren</li>
  <li>Keine Exploits, PoCs oder Umgehungsrezepte</li>
  <li>Keine Compliance-Zertifizierung und keine Rechtsberatung. Wer dieses Gate besteht, ist mit nichts konform, was auch auf der Methodenseite steht</li>
</ul>

<h2>Was wir von Ihnen brauchen</h2>
<ol>
  <li>Form: Tool-Aufrufe, MCP, RAG, Gedächtnis, mehrere Mandanten</li>
  <li>Das Release, das geprüft wird, und was sich darin geändert hat</li>
  <li>Ein Datenfluss- oder Architekturdiagramm, das die Kette zeigt</li>
  <li>Ihr Ziel-Launchfenster</li>
</ol>

<h2>Kontakt</h2>
<p>Schreiben Sie an <a href="mailto:jqkp3602@agent.qq.com">jqkp3602@agent.qq.com</a> mit diesen vier Punkten. Antwort in zwei Werktagen, zuerst Umfang und Zeitplan.</p>
<p>Oder überspringen Sie die Mail: <a href="/de/gate/">Selbstprüfung</a> laufen lassen, das exportierte Markdown schicken, und wir starten bei Ihren Urteilen.</p>""",
    },
    "notes": {
        "two-gates": {
            "title": "Eine Woche vor dem Launch prüfen",
            "desc": "Wenn die Sicherheit ein Feature eine Woche vor dem Launch zum ersten Mal sieht, kann sie nur noch unterschreiben oder stoppen. Deshalb zwei Gates: eines vor dem Bau, eines vor dem Launch, ein Kontrollsatz für beide. Was jedes findet, und wie man anfängt.",
            "h1": "Eine Woche vor dem Launch prüfen",
            "date": "2026-12-24",
            "read": "6 Min.",
            "body": """<p class="lede">„Sicherheit als Launch-Gate zu behandeln, ist bereits zu spät." Der Satz wird oft zitiert, und er zeigt auf etwas Echtes: wenn die Sicherheit ein Feature eine Woche vor dem Launch zum ersten Mal sieht, hat sie genau zwei Züge: unterschreiben oder das Release stoppen.</p>
<p>Die Schlussfolgerung sollte nicht „Gate weglassen" sein, sondern „ein Gate reicht nicht".</p>

<h2>Was ein Gate fragen kann und was nicht</h2>
<p>Ein Gate vor dem Launch kann Belege verlangen: ist die Autorisierung auf diesem Pfad durchgesetzt, kann externer Inhalt dieses Tool auslösen, ist der Aufruf im Log nachvollziehbar. Es <strong>kann</strong> keine Designfrage stellen: darf das Modell entscheiden, ob diese Mail rausgeht.</p>
<p>Wenn ein Team nur ein Gate hat, stellt sich jedes Designproblem davor an und wird zu Termin gegen Risiko. Die meisten Teams wählen den Termin, weil das Design zu diesem Zeitpunkt nicht mehr zu ändern ist.</p>

<p>Ein Gate wird selten offen abgelehnt. Es wird zu einem Unterschriftsblatt herabgestuft, und die Herabstufung beginnt meist beim ersten Mal, als es eine Frage stellte, die nicht mehr zu beantworten war.</p>

<h2>Der Unterschied zwischen beiden</h2>
<table>
  <thead><tr><th></th><th>Gate A: vor dem Bau</th><th>Gate B: vor dem Launch</th></tr></thead>
  <tbody>
    <tr><td class="id">Wann</td><td>Vor dem Einfrieren des PRD</td><td>Vor dem Release</td></tr>
    <tr><td class="id">Fragt</td><td>Trägt diese Form ein Risiko, das wir nicht wegdesignen können</td><td>Hat diese Version Belege</td></tr>
    <tr><td class="id">Typisches Urteil</td><td>Form ändern, Fähigkeit streichen, menschliche Prüfung ergänzen</td><td>GO / NO-GO / mit einer abgeschalteten Fähigkeit ausliefern</td></tr>
    <tr><td class="id">Kosten des Umbaus</td><td>Niedrig</td><td>Sehr hoch</td></tr>
    <tr><td class="id">Kontrollen</td><td><a href="/de/gate/#c-2-4">2.4</a>, <a href="/de/gate/#c-2-10">2.10</a>, <a href="/de/gate/#c-5-9">5.9</a></td><td><a href="/de/gate/#c-9-1">9.1</a>, <a href="/de/gate/#c-9-7">9.7</a>, <a href="/de/gate/#c-8-12">8.12</a></td></tr>
  </tbody>
</table>

<p>Die drei wertvollsten Punkte bei Gate A sind <strong>2.4 kein Auto-Approve</strong>, <strong>2.10 Topologie passt zur Aufgabe</strong> und <strong>5.9 Prüfung der lethalen Triade</strong>. Keiner ist ein Konfigurationsschalter; jeder ist eine Formentscheidung. Wer einmal entschieden hat „das Modell darf wirkungsstarke Aktionen selbst freigeben", „erst Multi-Agent, Design später" oder „private Daten plus fremde Inhalte plus ausgehende Kommunikation, alles drei", patch damit jede spätere Kontrolle an dieser Entscheidung herum.</p>
<p>Bei Gate B ist der härteste Punkt nicht die Breite des Scannings, sondern <strong>9.7 gescheiterte Evaluation blockiert das Release</strong>. Das macht aus „können wir ausliefern" eine entscheidbare Regel. Mit diesem einen Punkt hört das Gate auf, eine Empfehlung zu sein.</p>

<h2>Warum beide einen Kontrollsatz teilen</h2>
<p>Weil eine Trennung konkret kostet: die Liste von Gate A driftet in Architekturprinzipien ab, die auf keine Nummer mehr zeigen, und die von Gate B in eine Checkliste ohne Bezug zum Entwurf. Ein gemeinsamer Satz heißt: jeder Punkt, den Sie bei Gate A ausgesetzt haben, wird bei Gate B ein zweites Mal angesehen. Hält die Annahme noch?</p>
<p>Deshalb liefert dieses Projekt einen <a href="/de/checklist/">Satz von 100 Punkten</a> und zwei Playbooks. Die Playbooks sind dieselbe Liste, zu zwei Zeitpunkten anders gefragt.</p>

<h2>Wie man anfängt</h2>
<ol>
  <li>Nehmen Sie ein Feature, das noch nicht geschrieben ist, und laufen Sie Gate A mit der <a href="/de/gate/">Selbstprüfung</a>. Das Ziel ist nicht, alles zu bestehen; es ist, zwei bis vier Entscheidungen auf Formebene sichtbar zu machen.</li>
  <li>Schreiben Sie diese in den Abschnitt „was wir nicht tun" des PRD. Das wirkt deutlich besser als ein Abschnitt „Sicherheitsanforderungen".</li>
  <li>Laufen Sie Gate B vor dem Release. Ist ein P0 offen, liefern Sie nicht aus. Das ist keine Frage von Mut, sondern von Reihenfolge.</li>
</ol>
<p>Wenn Sie nur eine Sache zuerst tun können, dann 9.1, das goldene Set. Ohne es können Sie nicht beantworten, ob eine Änderung die Sache verschlechtert hat, und jedes bei Gate A besprochene Risiko bleibt unbelegbar.</p>""",
        },
        "configured-is-not-verified": {
            "title": "Drei Arten, wie eine Kontrolle erfüllt aussieht und es nicht ist",
            "desc": "Ein Häkchen im Prüfbogen ist noch kein Beleg. Drei Muster, die in fast jedem Review auftauchen, und die Frage, mit der man sie in einer Minute auflöst.",
            "h1": "Drei Arten, wie eine Kontrolle erfüllt aussieht und es nicht ist",
            "date": "2026-12-24",
            "read": "5 Min.",
            "body": """<p class="lede">Ein Häkchen im Prüfbogen ist kein Beleg. In fast jedem Review tauchen dieselben drei Muster auf, und jedes lässt sich mit einer Frage auflösen.</p>

<h2>Muster 1: die Stichprobe als Kontrolle</h2>
<p>„Wir haben es getestet, das Modell hat abgelehnt." Das ist ein Datenpunkt, keine Kontrolle. Ein Test zeigt, dass ein Fall einmal so ausgegangen ist. Eine Kontrolle ist etwas, das auch beim nächsten Fall greift, in einer anderen Formulierung, mit anderem Kontext, an einem anderen Tag.</p>
<p><strong>Die Frage:</strong> was passiert bei der Variante, die Sie nicht getippt haben? Wenn die Antwort „kommt darauf an, wie das Modell gerade antwortet" lautet, gibt es keine Kontrolle, sondern eine Hoffnung.</p>
<p>Kontrollen liegen im Code, in der Konfiguration oder im Prozess: eine Prüfung, die ablehnt, ein Berechtigungssystem, das verweigert, ein Mensch, der bestätigt. Alles, was nur im Verhalten des Modells liegt, ist keine Kontrolle.</p>

<h2>Muster 2: der Score als Sicherheitssignal</h2>
<p>„Unser Eval liegt bei 94 Prozent." Bei welchem Testset? Von wem geschrieben? Enthält es gegnerische Fälle? Ein Eval-Set ohne Angreifer misst, wie gut das Modell bei freundlichen Eingaben ist. Es sagt nichts über die Eingabe, die jemand absichtlich baut.</p>
<p><strong>Die Frage:</strong> welcher Fall im Set würde Sie dazu bringen, den Launch zu verschieben? Wenn keiner, ist das Set kein Gate, sondern ein Dashboard.</p>
<p>Ein Gate braucht mindestens einen Fall, der schon einmal etwas Rotes gezeigt hat. Ein Set, das immer grün ist, prüft nichts.</p>

<h2>Muster 3: die Freigabe als Dauerzustand</h2>
<p>„Das haben wir im März geprüft." Freigegeben war die Konfiguration von März. Seitdem: neues Modell, neuer Prompt, ein Tool mehr, ein Mandant mehr. Nichts davon war Teil der Freigabe.</p>
<p><strong>Die Frage:</strong> was genau war freigegeben, und was hat sich seither geändert? Wenn niemand die zweite Hälfte beantworten kann, ist die Freigabe abgelaufen.</p>
<p>Deshalb hängt die Version am Urteil. „Geprüft gegen v0.1.0" plus „Modell unverändert seit dem 12." ist eine Aussage. „Geprüft" allein ist keine.</p>

<h2>Was stattdessen als Beleg zählt</h2>
<ul>
  <li>Eine Codestelle, die die Prüfung macht, mit Pfad und Zeile</li>
  <li>Ein Test, den jemand anderes wiederholen kann, mit dem erwarteten Ergebnis</li>
  <li>Ein Laufzeit-Log, das den Fall zeigt, in dem die Kontrolle gegriffen hat</li>
  <li>Eine Person, die für die Entscheidung geradesteht, mit Datum</li>
</ul>
<p>Wenn keines der vier existiert, ist der Punkt offen. Offen ist nicht dasselbe wie schlecht: es heißt nur, dass es noch Arbeit gibt und das Gate das weiß.</p>

<p>Der Nutzen liegt nicht im Bogen. Er liegt darin, dass die Frage „können wir Donnerstag ausliefern" eine Antwort mit Beleg hat, statt einer mit Gefühl. <a href="/de/gate/">Die Selbstprüfung</a> führt genau diese vier Belegarten pro Kontrolle.</p>""",
        },
        "evals-dont-answer-thursday": {
            "title": "Was Evals, Scanner, Gateways und Gates jeweils abdecken",
            "desc": "Vier Werkzeuge, vier verschiedene Fragen. Warum ein hoher Eval-Score und ein grüner Scan zusammen noch keine Launch-Entscheidung sind, und wer im Werkzeugstapel welche Lücke schließt.",
            "h1": "Was Evals, Scanner, Gateways und Gates jeweils abdecken",
            "date": "2026-12-24",
            "read": "5 Min.",
            "body": """<p class="lede">Vier Werkzeuge, vier verschiedene Fragen. Sie überschneiden sich kaum, und genau deshalb kann ein hoher Eval-Score zusammen mit einem grünen Scan trotzdem eine offene Launch-Entscheidung bedeuten.</p>

<h2>Evals: kann das Modell die Aufgabe</h2>
<p>Ein Eval-Set beantwortet, ob das System die Aufgabe löst, für die es gebaut ist: Antwortqualität, Treue zum Kontext, Ablehnung bei fehlender Grundlage. Es ist das richtige Werkzeug für Modellwahl und Prompt-Iteration.</p>
<p>Es beantwortet nicht, ob jemand das System dazu bringen kann, etwas anderes zu tun. Im Eval-Set sitzt kein Angreifer, und die Fälle sind von denselben Leuten geschrieben, die das System gebaut haben.</p>

<h2>Scanner: sieht der Code schlecht aus</h2>
<p>SAST, Dependency-Scanning, Secret-Scanning und Prompt-Injection-Scanner finden bekannte Muster: eine nicht parametrisierte Abfrage, eine veraltete Bibliothek, einen Schlüssel im Repository, eine offensichtliche Injection.</p>
<p>Sie finden nicht, ob eine Berechtigung zur Laufzeit tatsächlich durchgesetzt wird, ob ein Tool-Aufruf ohne menschliche Freigabe durchgeht oder ob das Log den Aufruf später zeigt. Ein sauberer Scan sagt, dass der Code keine bekannten Muster enthält. Er sagt nicht, dass das System sich richtig verhält.</p>

<h2>Gateway: blockiert es die Eingabe</h2>
<p>Ein LLM-Gateway oder Firewall prüft Anfragen im Flug: Prompt-Injection-Muster, Datenabfluss, schädliche Inhalte. Das ist wertvoll und bleibt wertvoll.</p>
<p>Ein Gateway entscheidet über einzelne Anfragen. Es entscheidet nicht, ob ein Feature ausgeliefert werden darf, und es kennt ihren Entwurf nicht: ob das Modell ein wertvolles Tool auslösen darf, ob ein Mandant die Daten eines anderen sehen kann, ob es einen Rückfallweg gibt, wenn der Anbieter ausfällt.</p>

<h2>Das Gate: dürfen wir Donnerstag ausliefern</h2>
<p>Das Gate stellt die Frage, die die anderen drei offenlassen: hat diese Version für jede relevante Kontrolle einen Beleg, und wer unterschreibt dafür. Es prüft nicht, ob das Modell gut ist, ob der Code sauber aussieht oder ob eine Anfrage blockiert wird. Es prüft, ob die Entscheidung begründet ist.</p>
<p>Konkret: neun Domänen, hundert Kontrollen, jede mit Stufe und Beleg. Offenes P0 heißt No-Go, unabhängig davon, wie gut der Eval-Score aussieht.</p>

<h2>Wie sie zusammenspielen</h2>
<ul>
  <li>Evals liefern die Zahl für die Qualitätsdomäne und das goldene Set für 9.1</li>
  <li>Scanner liefern Belege für mehrere Kontrollen in Domäne 5 und 6, ersetzen sie aber nicht</li>
  <li>Das Gateway ist eine kompensierende Kontrolle für 1.3 und 6.4, kein Ersatz für 2.4</li>
  <li>Das Gate sammelt die Belege ein und macht daraus ein Urteil mit Namen</li>
</ul>
<p>Wer nur die ersten drei hat, hat Werkzeuge. Wer nur das Gate hat, hat ein Blatt ohne Substanz. Beides zusammen ergibt eine Entscheidung, die man am Donnerstag auch dann verteidigen kann, wenn jemand nachfragt.</p>

<p><a href="/de/checklist/">Die 100 Kontrollen</a> sind so geschrieben, dass sie die Lücken zwischen diesen Werkzeugen benennen, statt sie zu wiederholen.</p>""",
        },
    },
    "updates_page": {
        "title": "Änderungen | AI Launch Gate",
        "desc": "Versions- und Änderungshistorie des AI Launch Gate. Jede Änderung an der Checkliste wird festgehalten; zitieren Sie die Version.",
        "h1": "Änderungen",
        "lede": "Jede Änderung an Checkliste und Kontrollen wird festgehalten. Zitieren Sie die Version, z. B. „geprüft gegen v{{VERSION}}“.",
        "version_h": "v{{VERSION}}, {{TODAY}}",
        "how_h": "Wie die Version zu lesen ist",
        "how": [
            ("Major", "Domänen kommen hinzu oder werden zusammengelegt, Nummern neu vergeben"),
            ("Minor", "Kontrollen kommen innerhalb bestehender Domänen hinzu"),
            ("Patch", "Formulierung, Zuordnungen, Tippfehler"),
        ],
        "note": "Eine neue Kontrolle nummeriert bestehende nie um, weil externe Dokumente sie zitieren.",
    },
    "footer": {
        "cols": [
            ("Produkt", [
                ("Selbstprüfung", "/de/gate/", False),
                ("100 Kontrollen", "/de/checklist/", False),
                ("Methode", "/de/method/", False),
                ("Launch-Review", "/de/review/", False),
            ]),
            ("Lesen", [
                ("Notizen", "/de/notes/", False),
                ("Änderungen", "/de/updates/", False),
                ("Repository", "https://github.com/seo-seo/aisec-launch-gate", True),
                ("llms.txt", "/llms.txt", False),
            ]),
            ("viviai", [
                ("viviai.com", "https://viviai.com", True),
                ("learn.viviai.com", "https://learn.viviai.com", True),
                ("prompts.viviai.com", "https://prompts.viviai.com", True),
            ]),
        ],
        "family": 'Teil der Familie von <a href="https://viviai.com">viviai.com</a>. Die Hauptseite erklärt KI, diese prüft sie vor dem Launch.',
        "colophon": ("AI Launch Gate by viviai.com", "Kontrollen CC BY 4.0, Code Apache-2.0"),
    },
}
