# Ruflo – kostenlose persönliche Einrichtung

Status: Testkonfiguration, keine produktive Verbindung bestätigt.

## Verbindung

FreeLLMAPI und Ruflo auf demselben privaten Netzwerk betreiben. FreeLLMAPI nicht ohne geprüfte Authentifizierung öffentlich freigeben. Der Router braucht einen eigenen Unified API Key (nicht den OpenRouter-Schlüssel). Keine Schlüssel im Repository speichern.

```sh
export RUFLO_PROVIDER=openrouter
export OPENROUTER_BASE_URL=http://127.0.0.1:3001
export OPENROUTER_DEFAULT_MODEL=auto
# OPENROUTER_API_KEY über lokale sichere Umgebung mit Unified API Key belegen.
```

Für Railway wäre der private Host `freellmapi.railway.internal` zu prüfen; der Port ist installationsabhängig. `auto` erst nach Prüfung der freigegebenen kostenlosen Modelle aktivieren. Keine bezahlten Fallbacks erlauben. Agenten explizit mit Provider `openrouter` starten; Hintergrundarbeiter können ein separates Claude-CLI-Setup benötigen.

## Kosten und Betrieb

Keine kostenpflichtigen Anbieter, keine bezahlten Fallbacks, keine neuen Cloud-Abos. Bei fehlender Kostenabsicherung keinen Dauerbetrieb aktivieren. FreeLLMAPI hat derzeit keinen persistenten Datenträger auf Railway: vor Änderungen Datensicherung und Persistenz prüfen.

## Bedienung

Deutsch, TalkBack, große beschriftete Schaltflächen, keine Wischpflicht. Eine spätere Steueroberfläche muss echten Status vorlesen, Start/Stop an den Server anbinden und Zugangsdaten ausschließlich serverseitig halten. Derzeit ist keine produktive Steueroberfläche vorhanden.

## Quellen
- https://github.com/tashfeenahmed/freellmapi
- https://github.com/ruvnet/ruflo/discussions/4670
