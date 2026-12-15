# Ruflo – kostenlose persönliche Einrichtung

Status: Testkonfiguration; keine produktive KI-Verbindung bestätigt.

## Verbindung

FreeLLMAPI und Ruflo in einem vertrauenswürdigen privaten Netzwerk betreiben. FreeLLMAPI nicht ohne geprüfte Authentifizierung öffentlich freigeben. Der Router braucht einen eigenen Unified API Key (nicht den OpenRouter-Schlüssel). Keine Schlüssel im Repository speichern.

Die API-Adresse ist nach offizieller Dokumentation `http://localhost:3001/v1` für eine lokale Installation. Für Railway sind der private Host `freellmapi.railway.internal`, Port und Netzwerkpfad vor Nutzung zu prüfen.

Zuerst den lesenden Test `check_gateway.py` mit `FREELLMAPI_BASE_URL` und `FREELLMAPI_UNIFIED_KEY` in einer sicheren Laufzeitumgebung ausführen. Er sendet keine Modellanfragen. Ein `:free`-Namenszusatz allein garantiert keine Nullkosten.

Erst wenn der konkrete Anbieter, Modellpreis, harte Kostenbegrenzung und sämtliche Fallbacks geprüft sind, die Ruflo-Provider-Konfiguration aktivieren. Kein `auto` als Standardmodell und keine bezahlten Fallbacks. Fehlt eine sichere Konfiguration, keine Inferenz starten. Die konkreten Ruflo-Providerparameter müssen mit der eingesetzten Version verifiziert werden.

## Kosten und Betrieb

Keine neuen Cloud-Abos. Bei fehlender Kostenabsicherung keinen Dauerbetrieb aktivieren. FreeLLMAPI hat derzeit keinen persistenten Datenträger auf Railway: vor Änderungen Datensicherung und Persistenz prüfen.

## Bedienung

Deutsch, TalkBack, große beschriftete Schaltflächen, keine Wischpflicht. `control_panel.py` ist ein lokaler MCP-Prozesssteuerungs-Prototyp, kein Agenten-Dashboard. Eine spätere Steueroberfläche muss echten Status vorlesen, Start/Stop an den Server anbinden und Zugangsdaten ausschließlich serverseitig halten. Derzeit ist keine produktive Steueroberfläche vorhanden.

## Quellen
- https://github.com/tashfeenahmed/freellmapi/blob/main/docs/en/clients/01-agent-clients.md
- https://github.com/ruvnet/ruflo
