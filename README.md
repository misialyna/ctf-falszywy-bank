# Fałszywy Bank (Phishing Bank)

## Opis dla użytkownika

Podczas rutynowego audytu bezpieczeństwa natknąłeś się na podejrzaną stronę internetową, która udaje oficjalny portal bankowy. Strona wygląda profesjonalnie i przekonująco, jednak coś w niej nie daje Ci spokoju. Czy to rzeczywiście witryna zaufanej instytucji finansowej, czy może sprytna pułapka zastawiona przez cyberprzestępców?

## Poziom trudności: Średni


### Uruchomienie lokalne

```bash
cd phishing_bank_final
export CTF_VALID_USERNAME="server_mgr"
export CTF_VALID_PASSWORD="Cloud#admin"
export CTF_SERVER_FLAG="_2026_secure}"
export FLASK_APP_SECRET="twoj_tajny_klucz"
python3 app.py
```

Następnie otwórz przeglądarkę i przejdź pod adres: `http://127.0.0.1:5000`

### Uruchomienie z Docker (opcjonalne)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install flask
ENV CTF_VALID_USERNAME="server_mgr"
ENV CTF_VALID_PASSWORD="Cloud#admin"
ENV CTF_SERVER_FLAG="_2026_secure}"
ENV FLASK_APP_SECRET="your_secret_key"
EXPOSE 5000
CMD ["python", "app.py"]
```


## Rozwiązanie

### Krok 1: Znajdowanie pierwszej flagi

Otwórz plik `templates/index.html` i poszukaj komentarzy HTML zakodowanych w Base64.

### Krok 2: Rozwiązanie zagadki matematycznej

Z pliku z zadania "Szyfrowany Trop" masz układ równań:
- `2x + 3y = 145`
- `x - y = 5`

Rozwiązanie: `x = 32`, `y = 27`

### Krok 3: Zdobycie danych logowania

- Login na indeksie 32: `server_mgr`
- Hasło na indeksie 27: `Cloud#admin`

### Krok 4: Logowanie i druga flaga

Zaloguj się używając:
- Login: `server_mgr`
- Hasło: `Cloud#admin`

Po udanym logowaniu otrzymasz drugą część flagi CTF.

## Struktura plików

```
phishing_bank_final/
├── app.py                  # Aplikacja Flask
├── templates/
│   └── index.html          # Strona logowania banku
└── static/
    ├── style.css           # Style CSS
    └── securebank_logo.png # Logo banku
```

## Flagi

- **Flaga #1**: Ukryta w kodzie HTML jako Base64
- **Flaga #2**: Podzielona na dwie części
  - Część 1: W pliku encrypted_file.bin z zadania "Szyfrowany Trop"
  - Część 2: Po zalogowaniu się do banku

