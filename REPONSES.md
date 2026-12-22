# Atelier 2 — Réponses aux questions du bilan

## 1. Pourquoi conserver le brut intact ?

Écrire les corrections dans brut.observations effacerait les trois zéros effectivement reçus. Le fichier d’origine et la table raconteraient alors deux histoires différentes. Un rechargement du lot par l’atelier 1 réintroduirait les zéros. En séparant les corrections dans un fichier signé, on peut retrouver la valeur initiale, expliquer la modification et la réappliquer à chaque reconstruction.

## 2. Pourquoi comparer avec la dernière valeur publiée ?

Le dernier cours reçu peut appartenir à un lot refusé. Si un zéro devient la référence du jour suivant, le calcul de variation implique une division par zéro. Tant que le 4 décembre est retenu, la dernière cotation publiée avant cette date reste la référence. Une fois la correction publiée, elle peut servir de base aux calculs ultérieurs.

## 3. Quel seuil choisir pour chaque source ?

Un seuil de 10 % accepte jusqu’à 59 rejets sur 593 lignes IPC. Le lot pourrait ainsi perdre une division importante sans être bloqué. Pour les classeurs dont la structure est connue, un seuil de 1 % limiterait la tolérance à cinq rejets. Une règle distincte devrait exiger la présence de l’indice général. La configuration proposée ci-dessous suppose d’adapter audit pour lire le seuil propre à chaque source.

```toml
[publication.max_reject_rate_by_source]
bam = 0.10
hcp_cpi = 0.01
hcp_note = 0.05
worldbank = 0.05
```

Ces seuils sont une proposition à valider sur plusieurs publications. Les rejets liés aux indicateurs indispensables doivent être traités séparément du pourcentage global.

## 4. Quand préférer le PDF à Excel ?

Une note officielle peut annoncer une rectification avant la mise à jour du classeur. Si la note devient la référence pour l’indicateur concerné, il suffit d’attribuer à son motif une priorité numérique plus faible dans reference/series.csv, puis de reconstruire la table propre. Une exception limitée à un seul mois doit rester une correction ciblée pour éviter de changer tout l’historique.

## 5. Que changerait un délai maximal de 92 jours ?

Le classeur IPC présente un âge de 246 jours. Avec une limite de 92 jours, il serait retenu, alors que son calendrier réel est irrégulier. Lors d’une reconstruction, les mois uniquement couverts par Excel disparaîtraient de la série nationale publiée. Les mois couverts par les notes resteraient disponibles. Une limite de 365 jours, complétée par une surveillance du calendrier, convient mieux à cet exemple.

## 6. Comment détecter une source figée ?

Il s’agit d’un contrôle de cohérence temporelle. Pour une devise cotée chaque jour ouvré, on peut compter les dates distinctes sur trente jours et vérifier si le minimum égale le maximum. Une alerte de fraîcheur séparée traite les dates absentes. Une valeur inchangée mérite d’abord un avertissement, car certaines séries sont légitimement stables.

## 7. Pourquoi conserver deux quarantaines ?

À l’ingestion, un classeur tronqué rend tout le lot suspect. L’atelier 1 isole donc les fichiers et leurs motifs de rejet. À la préparation, le format peut être correct alors que seules quelques valeurs sont fausses. L’atelier 2 conserve les lignes concernées et leurs motifs. L’audit du lot décide ensuite si le reste est publiable. Le 4 décembre illustre cette distinction avec trois lignes isolées et une journée entière retenue.
