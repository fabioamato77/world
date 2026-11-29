name: Aggiorna dati Spagna
on:
  workflow_dispatch: {}
  schedule:
    - cron: "*/30 * * * *"      # rete di sicurezza: se il lavoro si ferma, ne riparte uno
permissions:
  contents: write
concurrency:
  group: spagna-dati
  cancel-in-progress: false
jobs:
  aggiorna:
    runs-on: ubuntu-latest
    timeout-minutes: 330
    steps:
      - uses: actions/checkout@v4
      - name: Controlla Newtral ogni 45 secondi
        run: |
          git config user.name "bot"; git config user.email "bot@users.noreply.github.com"
          fine=$((SECONDS + 19200))
          while [ $SECONDS -lt $fine ]; do
            python3 aggiorna_dati.py --config fonte-newtral.json || true
            if [ -f spagna-data.json ]; then
              git add spagna-data.json
              if ! git diff --cached --quiet; then
                git commit -q -m "dati: aggiornamento"
                for i in 1 2 3 4 5; do
                  git pull --rebase -X theirs -q && git push -q && break
                  sleep 2
                done
              fi
            fi
            sleep 45
          done
