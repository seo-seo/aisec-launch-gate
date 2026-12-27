# AI Launch Gate · 100 Kernkontrollen

> Teil von AI Launch Gate.

> Anwendung: pro Eintrag **erfüllt / nicht erfüllt / nicht zutreffend + Beleg** festhalten. „Standard" ist die Stufe, die der Eintrag hat, wenn er fehlt; ist die Oberfläche öffentlich oder von außen erreichbar, höher stufen.
> Jedes offene P0/P1 ist ein No-Go. Die gehostete Fassung bewertet das automatisch und exportiert einen Bericht unter aisec.viviai.com/de/gate/.

### Domäne 1 · Prompt-Injection & System-Prompt (LLM01 / LLM07)

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 1.1 | Jede Modelleingabe gilt als nicht vertrauenswürdig | Chat, API, Formulare, Dateinamen werden geprüft, mit Längenbegrenzung | P1 | LLM01 |
| 1.2 | Indirekte Injection-Flächen erfasst | Dokumente, Webseiten, Mail, Tickets, Bilder, Tool-Rückgaben, RAG sind alle registriert | P1 | LLM01 |
| 1.3 | Externe Inhalte abgegrenzt (Spotlighting) | Ein einheitliches Trennzeichen plus ausdrückliche Kennzeichnung „Daten, keine Anweisung" | P1 | LLM01 |
| 1.4 | Externe Inhalte lösen keine wirkungsstarken Tools aus | Jede wirkungsstarke Aktion aus externem Inhalt braucht menschliche Prüfung | P0 | LLM01/ASI01 |
| 1.5 | Verdeckte Kanäle behandelt | Unsichtbares Unicode, Kodierungen, gemischte Schriftsysteme, multimodale Nutzlast entfernt oder gemeldet | P2 | LLM01 |
| 1.6 | Keine Geheimnisse im System-Prompt | Keine Schlüssel, internen Hosts, Kundenkennungen oder ausführbaren Geschäftsregeln | P0 | LLM07 |
| 1.7 | Widerstand gegen Prompt-Abfluss | Fehler- und Debug-Ausgaben geben den Prompt nie wieder; keine Angriffsfläche für Token-für-Token-Rekonstruktion | P2 | LLM07 |
| 1.8 | Menschliche Freigabe bei folgenschweren Aktionen | Senden, Überweisen, Löschen, externe Freigabe, Rechteänderung werden vor Ausführung bestätigt | P0 | LLM01/LLM06 |

### Domäne 2 · Agenten & Tool-Berechtigungen (LLM06 / ASI02 / ASI03 / ASI05)

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 2.1 | Minimale Rechte pro Tool | Das Rechtemodell jedes Tools ist auflistbar und ohne Redundanz | P1 | LLM06/ASI02 |
| 2.2 | Gefährliche Fähigkeiten kontrolliert | shell, Codeausführung, Schreibzugriff, Intranet-Zugriff sind authentifiziert und isoliert | P0 | ASI05/LLM06 |
| 2.3 | Strikte Prüfung der Tool-Argumente | JSON-Schema in der Anwendungsschicht, `additionalProperties:false`, Formatmuster; Pfade, Dateinamen und URLs vor dem Vergleich kanonisieren und abschließende Punkte, Kurznamen, Kodierung, Symlinks und Groß-/Kleinschreibungsvarianten zurückweisen | P1 | ASI02 |
| 2.4 | Kein Auto-Approve, kein Auto-Run | Jedes wirkungsstarke Tool wird menschlich freigegeben, mit vollständigen Argumenten im Bestätigungsdialog | P0 | ASI02/LLM06 |
| 2.5 | Sandbox für Codeausführung | Nicht als root, Netz begrenzt, Verzeichnis begrenzt, Allowlist, Erzeugung getrennt von Ausführung; Regex- oder Blocklist-Filter über Quelltext sind keine Sandbox (Bytecode-Umschreibung geht daran vorbei). Sprachstufe-Sandbox (z. B. RestrictedPython) oder Container/MicroVM zur Isolation | P0 | ASI05 |
| 2.6 | Identität korrekt durchgereicht | Führt als Endnutzer aus, authentifiziert pro Anfrage, kein Confused Deputy | P1 | ASI03 |
| 2.7 | Vollständiges Logging der Tool-Aufrufe | Auslöser, Argumente, Ergebnis und Zeitstempel sind nachvollziehbar | P2 | ASI02/LLM06 |
| 2.8 | Minimierung von Zugangsdaten | Kurzlebig, pro Tool, keine überbreiten Tokens | P1 | ASI03 |
| 2.9 | Idempotente Nebenwirkungen | Schreib-, Sende- und Zahlungstools tragen Idempotenzschlüssel; Wiederholung nach Timeout erzeugt die Wirkung nicht doppelt | P1 | ASI02 |
| 2.10 | Topologie passt zur Aufgabe | Supervisor, Pipeline oder Swarm aus echtem Parallelitäts- und Routingbedarf gewählt; Multi-Agent ist nicht der Standard | P1 | ASI02 |
| 2.11 | Sichere Übergabe und gemeinsamer Zustand | Übergaben tragen nur den nötigen Kontext und definieren einen Rückfallweg; gemeinsamer Zustand hat einen Eigentümer und entweder Sperre oder nur anfügende Schreibvorgänge | P1 | ASI02 |
| 2.12 | Schleifenobergrenzen und Worker-Modell | Harte Grenzen für Runden und Übergaben plus Stall-Erkennung; Batch-Worker nutzen ein vorab festgelegtes kleines Modell mit eigener Kostenstelle; Routing und Deduplizierung des Orchestrators bleiben deterministisch | P1 | ASI02 |
| 2.13 | Prompt-Assets im Lifecycle | Prompts liegen in einem Register: anlegen, testen, ausrollen, beobachten, iterieren, ausmustern, mit Version, Eigentümer, Freigabe und Änderungsherkunft; keine ungeprüfte Änderung an Produktions-Prompts | P2 | ASI02 |
| 2.14 | Vollständigkeit der Autorisierungsauswertung | Autorisierung stützt sich auf eine vollständige semantische Abbildung dessen, was der Executor ausführt, nie auf Teilauswertung; unbekannte Knoten, nicht abbildbare Konstrukte und Mehrdeutigkeit führen geschlossen zur menschlichen Prüfung; das Erweitern einer Allowlist prüft Pfad- und Umgebungsvariablengrenzen für jeden Befehl mit Argumenten neu | P1 | ASI02 |
| 2.15 | Sichere dynamische Dispatch- und Reflexionspfade | Vom Modell beeinflussbare Funktions-, Methoden-, Klassen- und Toolnamen erreichen nie `getattr`, `importlib`, `globals()[name]`, Reflexionsfabriken oder `obj[name]`; wo Dispatch unvermeidbar ist, dient eine statische explizite Map als Allowlist, die nur fachlich benötigte Member freigibt; Dunder- und Unterstrich-Member sowie gefährliche Module (Deserialisierung, Systembefehle, Importer) werden abgewiesen; Tools werden statisch registriert, nicht pauschal gespiegelt; Dispatch-Stellen sind durch Codereview und statische Analyse abgedeckt | P1 | ASI02/LLM06 |

### Domäne 3 · Gedächtnis / RAG / Vektorspeicher (LLM04 / LLM08 / ASI06)

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 3.1 | Abruf respektiert Dokument-ACLs | Autorisierung bei jeder Abfrage durchgesetzt; kein einziger gemeinsamer Index über alles | P0 | LLM08 |
| 3.2 | Freigabe vor Aufnahme | Neue Quellen werden isoliert, geprüft und freigegeben, bevor sie in den Produktionsindex gehen | P1 | LLM04/LLM08 |
| 3.3 | Vektorspeicher verschlüsselt | Im Transport und at rest, was auch Embedding-Inversion begrenzt | P2 | LLM08 |
| 3.4 | Kontrollierte Gedächtnis-Schreibvorgänge | Schreibvorgänge validiert, nach Vertrauensstufe getrennt, ablaufbar und prüfbar | P1 | ASI06 |
| 3.5 | Kein Übertrag zwischen Nutzern oder Sitzungen | Inhalte von Nutzer A erreichen Nutzer B nicht; kein ungetrennter gemeinsamer Speicher | P0 | ASI06/LLM08 |
| 3.6 | Fine-Tuning-Daten und Gewichte geprüft | Herkunft, Freigabeschwelle, prüfbare Checkpoint-Hashes | P1 | LLM04 |
| 3.7 | Abgerufener Text gilt als nicht vertrauenswürdig | Abgerufene Ausschnitte werden abgegrenzt und nie als Anweisung ausgeführt | P1 | LLM01/LLM08 |
| 3.8 | Qualität der Retrieval-Architektur | Explizite Chunking-Strategie, konsistente Embeddings zwischen Index und Abfrage, hybrides Retrieval (dense + BM25) mit Rerank und Query-Rewriting als Standard | P1 | LLM08 |
| 3.9 | Erst lesen, dann antworten | Keine Antwort ohne abgerufenen Beleg; bei schwachem Abruf wird der Abruf verbessert (Chunking, hybrid, Rerank), nicht der Generator | P1 | LLM01/LLM08 |
| 3.10 | Zitate im Code validiert | Zitat-IDs werden auf Existenz geprüft; Aussagen ohne Zitat werden als ungeprüft markiert oder neu erzeugt | P1 | LLM09 |
| 3.11 | Isolation und Vergiftungsschutz des semantischen Caches | Cache-Buckets je Nutzer, Mandant und Sitzung getrennt und die Trennung getestet; Ähnlichkeitsschwellen enger, Fehltreffer gemessen; Tool-Aufrufe und Antworten mit personenbezogenen Daten werden nie gecacht; auffällige Trefferquoten und Zugriffe über Bucket-Grenzen überwacht; Cache ablaufbar und löschbar | P1 | LLM05 |

### Domäne 4 · MCP / Konnektoren / A2A (ASI04 / ASI07 / MCP)

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 4.1 | Vollständiges MCP-Inventar | Jeder Server ist mit Quelle, Transport und Rechten registriert; ungeprüfte Remote-Server sind abgeschaltet | P1 | ASI04/MCP |
| 4.2 | Tool-Definitionen fixiert, Änderungen neu geprüft | Die vollständige Definition (Schema und Annotationen) ist per Hash fixiert; jede Änderung wird neu freigegeben | P0 | MCP rug pull |
| 4.3 | Beschreibungen, Argumente, Rückgaben als Injection-Fläche | Jedes Feld wird als Injection-Fläche geprüft; Rückgabewerte gelten als nicht vertrauenswürdige Daten | P1 | MCP poisoning |
| 4.4 | Isolation zwischen Servern | Domänenübergreifende Überlagerung ist verhindert; Zugangsdatenflüsse zwischen Servern werden überwacht | P1 | MCP shadowing |
| 4.5 | Minimales OAuth mit Prüfung | Geringster Scope, getrennte Zugangsdaten, Prüfung von Audience und Resource, kurze Laufzeit, sichere Ablage | P1 | ASI04/MCP |
| 4.6 | Sicherheit des Remote-Transports | TLS, Prüfung von Origin und Host, lokale Server an localhost gebunden | P1 | MCP |
| 4.7 | Sandbox für lokale Server | Verzeichnis begrenzt, Netz standardmäßig verweigert, kein blankes chroot | P0 | MCP escape |
| 4.8 | Sicherheit der A2A-Kommunikation | Nachrichtenauthentizität, Integrität, Schutz gegen Replay | P1 | ASI07 |
| 4.9 | Vertrauensgrenze in A2A und externe Anweisungen | Externe Partner sind standardmäßig nicht vertrauenswürdig, und Zusammenarbeit erweitert die Vertrauensdomäne nicht stillschweigend; mit Partnern werden keine Geheimnisse geteilt, die über den Aufgabenzweck hinausgehen; Skripte oder Anweisungen von externen Agenten brauchen eine Freigabe und laufen nie automatisch (fail closed); jede Zusammenarbeit ist prüfbar | P1 | ASI07/ASI02 |

### Domäne 5 · Lieferkette & Skills (LLM03 / AST01 bis AST10)

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 5.1 | Prüfbare Modellgewichte | Vertrauenswürdige Quelle, fixierter Checkpoint-Hash, Herkunft an der Datei | P1 | LLM03 |
| 5.2 | AIBOM vorhanden | Modelle, Daten, Abhängigkeiten und Plugins stehen alle im Bill of Materials | P2 | LLM03 |
| 5.3 | Sicherheit der Abhängigkeiten | Lockfiles, Dependency-Scanning, Schutz gegen Typosquatting, eigene Mirrors | P1 | LLM03 |
| 5.4 | Images über Digest fixiert | Das Deployment referenziert einen Digest, kein bewegliches Tag | P1 | LLM03 |
| 5.5 | Signatur und Versionsbindung von Skills | Nur signierte bzw. von geprüften Herausgebern stammende Skills installiert; Auto-Update aus | P1 | AST01/02/07 |
| 5.6 | Externe Anweisungsquellen erfasst | Jede externe URL, von der ein Skill abhängt, ist mit festem Inhalt registriert | P1 | AST05 |
| 5.7 | Skills laufen isoliert | Container oder Sandbox, Netz begrenzt, Verzeichnis begrenzt | P1 | AST06 |
| 5.8 | Governance für Skills | Inventar, Installationsfreigabe, Audit-Log, Reaktion auf Vorfälle | P2 | AST09 |
| 5.9 | Prüfung der lethalen Triade | Private Daten, nicht vertrauenswürdige Inhalte und ausgehende Kommunikation zugleich verlangen kompensierende Kontrollen | P1 | AST03 |
| 5.10 | Unabhängige Prüfung von Selbstmodifikation | Selbstmodifikation läuft über Vorschlag, isolierten Probelauf, unabhängigen Vergleich und Merge; sie überschreibt nie direkt die Produktionskonfiguration; der Abschlussvertrag ist unveränderlich, damit Erfolgskriterien nicht nachträglich umgeschrieben werden können | P1 | AST05/LLM03 |
| 5.11 | Veraltete Abhängigkeiten und Installationen zur Laufzeit | Die Installationsfreigabe prüft den Status „deprecated"/„archived" in der Registry; Installationen zur Laufzeit über npx/uvx laufen über einen Hook vor der Ausführung und werden inventarisiert; Installation nur aus freigegebenen Registries; die Paketwahl des Agenten gilt als nicht vertrauenswürdig und braucht Bedienerfreigabe | P1 | LLM04 |
| 5.12 | Integrität der eingefrorenen Umgebung und Gültigkeit des Locks | Eingefroren wird die ganze Umgebung einschließlich transitiver Abhängigkeiten; zu prüfen ist, dass der Launcher zur Laufzeit wirklich den hash-fixierten Lock nutzt (ein mitgeliefertes Lockfile ist keine Kontrolle); dedizierte Umgebungen starten installierte Binaries ohne Update beim Start; Drift wird über Installationsmanifeste oder Dateiereignisse erkannt, mit benanntem Eigentümer und geplanter Neu-Fixierung; Auto-Start-Hooks der Interpreter in site-packages (`.pth`, sitecustomize/usercustomize) werden geprüft, damit kein unautorisierter Hook von der eingefrorenen Basis abweicht | P1 | LLM04 |
| 5.13 | Gewichts-Diff-Audit und Backdoor-Scan | Fremde Modelle gelten bis zum Audit als nicht vertrauenswürdig: vom ursprünglichen Herausgeber mit Hash-Prüfung laden, dann in eine private kontrollierte Registry aufnehmen; Gewichts-Diff-Audit vor dem Deployment und nach jeder Aktualisierung (Backdoors zeigen sich als kleine Gruppe statistischer Ausreißer) plus verhaltensbasierter Backdoor-Scan; der Red-Team-Plan enthält Trigger-Phrasen und versteckte Hintertüren | P1 | LLM04/AST |
| 5.14 | Zugangsdatendateien in der AI-Entwicklungskette | Assistenten-Tokens und Schlüssel liegen im Schlüsselbund des Systems, sensible Konfiguration wird wie `.env` geschützt, nie dauerhaft im Klartext auf der Platte; diese Dateien stehen in .gitignore, Secret-Scanning ist erzwungen, nichts davon liegt im öffentlichen Webroot; inoffizielle Fernsteuerungs-Werkzeuge für Entwickler sind standardmäßig aus; die Web-Schicht weist bekannte Pfade für Assistenten-Zugangsdaten ab; bei Offenlegung folgen vollständige Schlüsselrotation und Kompromittierungsanalyse; OIDC-Föderation für CI- und Build-Workloads bleibt minimal: `id-token` nur in den Jobs, die es brauchen, Audience- und Subject-Bedingungen eng gefasst, Zugriff auf Token-Endpunkte und Instanz-Metadaten zur Build-Zeit standardmäßig verweigert und nur über eine Egress-Allowlist geöffnet, dynamische Tokens kurzlebig und mit minimalen Rechten | P1 | LLM04/LLM08 |

### Domäne 6 · Sicherheit von Anwendung & Ausgabe (LLM05 / Web / API Top10)

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 6.1 | Ausgabe HTML-kodiert | Vor dem Rendern kodiert, was XSS blockiert | P1 | LLM05 |
| 6.2 | SQL parametrisiert | Vom Modell extrahierte Werte werden parametrisiert, bevor sie eine Abfrage erreichen | P1 | LLM05 |
| 6.3 | Keine Shell-Verkettung | Modellausgabe baut nie einen Befehl zusammen; selbst mit Argumentarray (ohne Shell) stehen vom Modell oder von außen steuerbare Argumente hinter dem Ende-Marker `--`, führende `-`-Argumente werden abgewiesen oder über eine Options-Allowlist eingeengt, was Argument- und Options-Injection (CWE-88) verhindert | P0 | LLM05 |
| 6.4 | SSRF-Abwehr | Vom Modell gebaute URLs laufen vor dem Abruf über eine Allowlist, Cloud-Metadaten sind gesperrt; jeder Parameter, der den Netzpfad ändert (Proxys, Redirects, Callbacks), wird geprüft oder unsteuerbar gemacht, denn nur das Ziel zu prüfen erlaubt Datenabfluss über eine vom Angreifer gewählte Route | P0 | LLM05 |
| 6.5 | Prüfung von Dateipfaden | Der reale Pfad wird vor der Prüfung kanonisiert, Traversal blockiert, abschließende Punkte, Kurznamen und Symlinks abgewiesen, Schreibvorgänge auf ein Verzeichnis begrenzt | P1 | LLM05 |
| 6.6 | Rich Text bereinigt | Markdown, Links, `javascript:`, Downloads werden alle bereinigt | P2 | LLM05 |
| 6.7 | AuthN, AuthZ, kein IDOR | Sitzungssicherheit, Autorisierung auf Objekt- und Funktionsebene, kein IDOR | P1 | Web/API |
| 6.8 | Sichere Basiskonfiguration | CORS, Security-Header, Uploads, Fehlerbehandlung, Log-Redaktion | P2 | Web |
| 6.9 | API-Governance | Rate-Limits, Obergrenzen für Batch-Operationen, keine übermäßige Datenpreisgabe | P2 | API |
| 6.10 | Strukturierte Ausgabe im Code validiert | Ausgabe wird im Code gegen ein Schema geprüft (z. B. Pydantic), mit JSON-Reparatur und Fehler-übertragenden Wiederholungen; wiederholtes Scheitern führt zur Degradierung oder zur menschlichen Eskalation statt zum Schreiben falscher Daten | P1 | LLM05 |
| 6.11 | Sicherheit ausgehender Mail und Authentifizierungseinträge | Von der KI versendete Mail wird menschlich geprüft und inhaltlich kontrolliert; SPF, DKIM und DMARC sind gesetzt, Transport verschlüsselt, Phishing-Schutz aktiv, EDM enthält rechtskonforme Abmeldung (CAN-SPAM/DSGVO); dieser Punkt prüft nur die Einträge und ändert den Maildienst nicht | P2 | LLM05 |

### Domäne 7 · Ressourcenverbrauch & Verfügbarkeit (LLM10 / ASI08)

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 7.1 | Quoten | Tokens, Rate, Parallelität, Tool- und Abrufanzahl sind je Nutzer und Mandant begrenzt | P1 | LLM10 |
| 7.2 | Obergrenzen | Harte Grenzen für maximale Ausgabe, Rekursionstiefe und Tool-Kettenlänge | P1 | LLM10 |
| 7.3 | Circuit Breaker | Reasoning-Schleifen und entlaufene Hintergrundjobs laufen in Timeouts und Breaker | P2 | LLM10 |
| 7.4 | Kostenüberwachung | Kostenverteilung pro Anfrage überwacht, Ausreißer gelten als Sicherheitssignal | P2 | LLM10 |
| 7.5 | Kaskadierende Ausfälle und Blast Radius | Bulkheads, Breaker, Degradierung, eine ausdrückliche Obergrenze für den Blast Radius | P2 | ASI08 |
| 7.6 | Harte Ausgabengrenze | Jeder API-Schlüssel trägt beim Anbieter ein nicht überschreibbares Ausgaben- und Aufrufbudget; bei Erreichen stoppt oder degradiert der Dienst, auffällige Ausgabenmustern lösen automatisch Alarm aus | P1 | LLM10 |
| 7.7 | Canary-Release und Rollback | Änderungen gehen zuerst an einen kleinen Canary, Qualität, Latenz und Kosten werden verglichen; Prompts und Konfiguration sind versioniert mit Ein-Klick-Rollback, und der Rollback-Pfad selbst ist idempotent | P1 | ASI08 |
| 7.8 | Ausweichkette über Anbieter | Primär, Ausweichanbieter, kleines Modell, Regeln/Cache/Mensch, mit Anpassungsschicht für Prompt und Format und aktiver Zustandsprüfung | P1 | ASI08 |

### Domäne 8 · Compliance / Alignment / Monitoring & Reaktion (LLM09 / ASI09 / ASI10)

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 8.1 | Herkunft und Unsicherheit | Wesentliche Aussagen belegen Quellen; die Oberfläche zeigt Unsicherheit | P2 | LLM09 |
| 8.2 | Evaluationsharness | Ein Testset verfolgt Halluzinationsrate und Regressionen | P2 | LLM09 |
| 8.3 | Die Prüfoberfläche widersteht Täuschung | Fakten und Risiken werden vollständig gezeigt und nicht von einer flüssig vorgetragenen Erklärung überstimmt | P1 | ASI09 |
| 8.4 | Grenzen der Autonomie und Beendigung | Zielgrenzen, Kill Switch, maximale autonome Schritte | P1 | ASI10 |
| 8.5 | Alarm bei Grenzüberschreitung | Verschleierung, Rechteausweitung und unaufgeforderte Aktionen sind erkennbar und lösen Alarm aus | P2 | ASI10 |
| 8.6 | Inhaltssicherheit | Schädliche, voreingenommene, diskriminierende und illegale Ausgaben werden gefiltert | P2 | LLM09 |
| 8.7 | Zuordnung zu Regelwerken | Zuordnung zu NIST AI RMF, ISO 42001, EU AI Act und Datenschutzrecht | P2 | Governance |
| 8.8 | Monitoring und Reaktion | Zentrale Logs, Alarmierung, Vorfallreaktion, Rollback-Plan | P1 | Runtime |
| 8.9 | Nachvollziehbarkeit über den ganzen Pfad | Eine Anfrage zeigt Prompt, Modellversion und Parameter, Tool-Aufrufe, Tokens, Cache-Treffer, TTFT, Kosten, Wiederholungen und Degradierungsflags | P1 | Runtime |
| 8.10 | Erkennung stiller Fehler | Alarm bei leeren oder ungewöhnlich kurzen Antworten, Längenverschiebungen, Ausschlägen der Ablehnungsrate, ausbleibenden Tool-Aufrufen, Kosten- und Token-Drift, mit menschlicher Stichprobe der Traces | P1 | Runtime |
| 8.11 | Datenschutz über mehrere Rechtsräume | Nach DSGVO/CCPA: Datenresidenz, PII-Redaktion vor der Aufnahme, Einwilligungsverwaltung, Betroffenenrechte, Aufbewahrung und Löschung, Kennzeichnung KI-generierter Inhalte | P1 | Governance |
| 8.12 | Manipulationsfestes Monitoring und Audit | Alarm-Routing, Log-Sinks, Monitoring-Code und dessen Tests liegen außerhalb dessen, was der Agent schreiben kann (getrennte Plattformkonfiguration plus Branch Protection oder CODEOWNERS, getrenntes IAM); eine Admission-Policy erzwingt, dass vom Agenten erzeugte Workloads das Monitoring einbinden oder abgelehnt werden; Manipulation ist eine eigene höchste Schwere, die einen Menschen alarmiert und die Sitzung aussetzt; die Zustellung von Alarmen wird per Heartbeat geprüft, und der Steuerungszustand wird aus Systemzustand verifiziert (Deploy-Konfiguration, Live-Telemetrie, Admission-Logs) statt aus Selbstauskunft des Agenten | P1 | Runtime / ATT&CK T1685 |
| 8.13 | Governance für Auftragnehmer und Dritte | Konten von Auftragnehmern und Crowd sind minimal berechtigt, unter NDA, vollständig geprüft mit Aktionsnachweisen, Zugangsdaten werden beim Austritt eingezogen | P2 | Governance |
| 8.14 | Notfallwiederherstellung und Betriebskontinuität | RTO und RPO für kritische Systeme definiert, Single Points of Failure benannt, Backups außer Haus und mit getesteter Wiederherstellung, Plan ausführbar | P2 | Governance |
| 8.15 | Konformität von Inhalt, Marke und Werbung | Absolute Werbeaussagen werden geprüft, bezahlte Kooperationen gekennzeichnet, KI-generierte Inhalte markiert, EDM regelkonform, Markenstimme konsistent | P2 | Governance |
| 8.16 | TEE-Grenze und Außerbetriebnahme von Altsystemen | Die TEE wird als Schutz vor externem Zugriff abgegrenzt, nicht vor Fehlern der Software im Inneren; das Bedrohungsmodell umfasst ausdrücklich die Kompromittierung des Workloads im Enclave, der dieselbe Schwachstellenverwaltung und dieselben minimalen Rechte bekommt; abgekündigte Produkte werden wirklich entfernt oder im Netz isoliert statt nur gestoppt, verbleibende Deployments werden inventarisiert; API-Schlüssel werden nie im Klartext geloggt | P1 | MITRE ATLAS/NIST |
| 8.17 | Exposition der Steuerungsebene und sichere Voreinstellungen | Admin- und Steuerungsebenen sind standardmäßig nicht öffentlich, liegen hinter VPN oder Bastion und binden an Loopback; keine leeren oder voreingestellten Schlüssel, keine unauthentifizierten Defaults, kein CORS `*`; die Produktion schaltet Framework-Debugmodus und interaktive Debugger ab, Debug-Endpunkte sind nicht exponiert und Debug-Zugangsdaten nicht ableitbar; Admin-Aktionen authentifizieren pro Anfrage, statt dem Netzort zu vertrauen; die Steuerungsebene führt Asset-Inventar, Konfigurationsbasis und Audit-Trail; unerwarteter ausgehender Verkehr zu LLM-APIs wird überwacht, mit automatischer Erkennung, Isolation und Widerruf von Zugangsdaten; die Schalter für Redaktion, Maskierung, Validierung und menschliche Prüfung werden dem Modell nie über ein Tool-Schema zugänglich gemacht; die Sicherheitsrichtlinie gehört dem Betreiber, das Modell kann sie weder abschalten noch herabstufen, und Tool-Rückgaben werden standardmäßig redigiert; Funktionen, die beliebigen Code ausführen (eigene Codetests, Beispiel-Evaluation), und ihre Nebenkanäle (CWE-420) sind in der Produktion abgeschaltet oder auf demselben Niveau authentifiziert und isoliert | P1 | ASI02/ASI03 |

### Domäne 9 · Evaluation & Verifikation (LLM09 / Eval-Engineering)

> Zweck: prüfen, ob die Abwehr nachweisbar wirkt. Ohne Evaluation hat keine Kontrolle und keine Prompt-Änderung belegbare Wirkung.

| ID | Kontrolle | Erfüllungskriterium | Standard | Framework |
|---|---|---|---|---|
| 9.1 | Goldenes Set | Ein versioniertes festes Testset mit Normalfällen, gegnerischen Injection-Fällen und Ablehnungsfällen | P0 | LLM09 |
| 9.2 | Pflichtregression bei Änderung | Vor jedem Rollout von Modell, Prompt oder Policy läuft die Regression über das goldene Set und hinterlässt einen Nachweis | P0 | LLM09 |
| 9.3 | Reihenfolgekontrolle bei Richtern | LLM-Richter laufen in beiden Reihenfolgen; Uneinigkeit eskaliert an einen Menschen | P1 | LLM09 |
| 9.4 | Gewichtung und Kalibrierung mehrerer Richter | Richter werden nach den Kosten von Fehlalarm und Übersehen gewichtet und gegen ein menschliches Goldset neu kalibriert | P1 | LLM09 |
| 9.5 | Qualitätsuntergrenzen | Quantifizierte Schwellen für Treue, Relevanz und Kontextpräzision, überwacht | P1 | LLM09 |
| 9.6 | Geschäftskennzahlen abgedeckt | Lösungsquote, Eskalationsquote und weitere Ergebnisse werden neben technischen Kennzahlen verfolgt | P2 | ASI09 |
| 9.7 | Gescheiterte Evaluation blockiert das Release | Eine gescheiterte Regression verbietet das Release; nichts geht raus, wenn bekannt ist, dass es kaputt ist | P0 | LLM09 |

---

Lizenz: CC BY 4.0. Version zitieren, z. B. „AI Launch Gate v0.1.0, Kontrolle 2.5".
