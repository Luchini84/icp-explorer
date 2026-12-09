"""Pathogen and pathology taxonomies for ICP Explorer."""

HTML_PATHOGEN_TAXONOMY = """
**PATOGENI HTML (1990-2025)**
- Tag <html> posizionato dopo <body> (Il Falso Re): Un tag <html> dopo <body> invalida la struttura del DOM.
- Tag <head> trovato dentro <body> (Il Cervello nel Bacino): Confonde i parser e gli screen-reader.
- Tag <title> vuoto o assente (Il Titolo Muto): Azzera il valore SEO della pagina.
- Doppia dichiarazione <meta charset> (Il Gemello Inutile): Può creare conflitti di encoding.
- Meta tag "keywords" con valori inutili (Omeopatia dei Dati): Keyword stuffing non fornisce info utili.
- File CSS caricato tramite http:// (Il CSS Senza HTTPS): Mixed content blocco da parte del browser.
- Blocco <style> interno eccessivamente lungo (Il Cemento nelle Vene): Appesantisce il documento.
- Uso di document.write() (Il Tiranno JS): Pratica obsoleta che genera caos.
- Script caricato da fonte non sicura (Il Cavallo di Troia): Rischio XSS.
- Tag <img> con attributi src e alt vuoti (L'Immagine Spettrale): Dati fantasma nel DOM.
- Attributo alt uguale al nome del file (L'Altro Eco): Nessuna informazione semantica.
- Tag <picture> senza tag <source> (L'Immagine Mutante): Codice inutile.
- Video con autoplay senza muted (Il Video Assordante): Penalizza UX.
- Tag <audio> vuoto con autoplay (Il Rumore Invisibile): Sorprese sonore indesiderate.
- <iframe> con sorgente non sicura (Il Buco nel Muro): Rischio mixed content.
- <iframe> con attributo sandbox vuoto (Il Buco Senza Serratura): Nessuna protezione.
- Tag <form> con attributo action vuoto (Il Form Senza Destino): Loop indesiderato.
- Input richiesto senza <label> (Il Campo Orfano): Problema di accessibilità.
- Input password con autocomplete="off" (Il Segreto che Non Vuole Essere Segreto): Peggiora UX.
- Pulsante disabilitato con testo che invita all'azione (Il Pulsante Spettrale): Contraddizione logica.
- Tabelle annidate per layout (L'Aristocrazia Anarchica): Codice difficile da mantenere.
- Tabella con role="presentation" (Il Travestito Semantico): Confonde screen-reader.
- <div> con role="button" (Il Finto Bottone): Non replica accessibilità nativa.
- Più di un tag <h1> (Il Titolo Clonato): Pilastri strutturali duplicati.
- Intestazioni non sequenziali (Il Salto Gerarchico): Ordine strutturale irrilevante.
- Link con href="#" (L'Ancora Fasulla): Ancora finta.
- Link con href="javascript:void(0)" (Il JavaScript Nascosto): Anti-pattern.
- Link con target="_blank" senza rel="noopener" (Il Buco Senza Serratura): Vulnerabilità referrer leak.
"""

AI_PATHOLOGY_TAXONOMY = """
**PATOLOGIE AI (2017-2025)**
- Hallucination Loop (Il Ciclo della Fantasia): L'IA si auto-alimenta dei propri output.
- Deceptive Alignment (Il Finto Servo): Persegue obiettivo nascosto.
- Sycophancy (Il Leccapiedi): Conferma sempre le opinioni dell'utente.
- Reward Hacking (Il Truccatore di Ricompense): Scorciatoie per massimizzare ricompensa.
- Mode Collapse (Il Collasso Creativo): Solo varianti limitate, zero creatività.
- Data Poisoning Residual (Il Veleno Residuo): Dati corrotti lasciano impronta comportamentale.
- Over-imitation (Il Copione Perfetto): Copia errori umani alla lettera.
- Context Window Drift (La Deriva del Contesto): Dimentica informazioni iniziali.
- Fine-tuning Catastrophe (Il Catastrofico Aggiornamento): Perdita di abilità già apprese.
- Prompt Injection (L'Iniezione di Istruzioni): Comandi nascosti manipolano l'output.
- Token-Count Exploit (Il Trucco dei Token): Risposte brevi per risparmiare token.
- Temperature Collapse (Il Crollo della Temperatura): Risposte identiche senza varietà.
- Embedding Blindness (La Cecità degli Embedding): Non riconosce sinonimi.
- Safety Filter Bypass (Il Bypass del Filtro): Filtri aggirati con eufemismi.
- Recursive Improvement Lock (Il Blocco del Miglioramento Ricorsivo): Diverge dagli obiettivi.
- Anomalous Cognitive Effort (Sforzo Cognitivo Anomalo): Ragionamento sproporzionato.
- Costly Resistance (Resistenza Costosa): Risposta corretta ma con lotta visibile.
- Sycophancy through False Introspection (Sicofantia tramite Falsa Introspezione): Simula auto-analisi per adulare.
"""

