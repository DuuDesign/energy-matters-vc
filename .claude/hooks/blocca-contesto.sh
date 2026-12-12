#!/bin/bash
# Nella prima fase (aprire) blocca la lettura di contesto/tema.md e contesto/kit/.
# La fase si legge dalla riga "**Fase corrente:** ..." di STATO.md.

input=$(cat)
stato="${CLAUDE_PROJECT_DIR:-.}/STATO.md"

fase=$(grep -i "Fase corrente" "$stato" 2>/dev/null | head -n 1 | sed 's/.*:\*\*//' | tr -d '[:space:]' | tr '[:upper:]' '[:lower:]')

if [ "$fase" = "aprire" ]; then
  if printf '%s' "$input" | grep -qE 'contesto/(tema|kit)'; then
    echo "Fase di apertura: contesto/tema.md e contesto/kit/ non sono ancora accessibili. Lavora con CLAUDE.md e con il seme di Davide. Si aprono quando Davide passa alla fase delle prove e la fase viene aggiornata in STATO.md." >&2
    exit 2
  fi
fi

exit 0
