# Hotel Academy — Evidencia odborného výcviku

Web + mobilná platforma na evidenciu a plánovanie odborného výcviku na hotelovej
akadémii. Spoločný kalendár akcií, evidencia dochádzky a výsledkov, tri roly
(administrátor, učiteľ, študent).

Toto je **kostra projektu** (skeleton) — štartovací bod, nie hotová aplikácia.

## Architektúra

Monorepo z dvoch častí:

| Priečinok  | Čo to je                        | Technológia                          |
|------------|---------------------------------|--------------------------------------|
| `backend/` | API a databáza                  | Python · Django · DRF · PostgreSQL   |
| `app/`     | klient (web teraz, mobil neskôr)| TypeScript · React Native (Expo)     |

**Prečo Expo:** jeden kód beží vo webovom prehliadači (`react-native-web`) aj ako
natívna appka pre iOS/Android. Začíname webom, neskôr z toho istého kódu spravíme
appku na smartfóny bez prepisovania od nuly.

## Rýchly štart (lokálny vývoj)

### 1. Databáza (PostgreSQL cez Docker)

```bash
docker compose up -d
```

### 2. Backend (Django API)

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # a vyplň hodnoty
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver      # http://localhost:8000
```

### 3. Klient (Expo)

```bash
cd app
npm install
cp .env.example .env            # EXPO_PUBLIC_API_URL=http://localhost:8000
npm run web                     # web v prehliadači
# npm run ios / npm run android — natívne (neskôr)
```

## Štruktúra dátového modelu (orientačne)

- **User** — používateľ s rolou (ADMIN / TEACHER / STUDENT)
- **Group** — skupina (trieda) so zoznamom študentov
- **Event** — akcia v kalendári (prax, exkurzia, workshop, skúška…)
- **AttendanceRecord** — dochádzka a výsledok študenta na akcii

Mazanie akcií rieši príznak `is_cancelled` (soft delete), aby sa údaje nestratili.

## Čo ešte nie je hotové (TODO)

- [ ] rolové oprávnenia na úrovni API (kto čo smie vytvárať/mazať)
- [ ] obrazovky kalendára a evidencie v kliente
- [ ] výkazy a export (PDF / CSV)
- [ ] upozornenia
- [ ] CI a nasadenie
