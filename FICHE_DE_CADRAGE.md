# Fiche de cadrage — fil rouge

*Une page. Mise à jour chaque lundi. Validée par le parrain.*

| Rubrique | Question à laquelle elle répond | Réponse |
|---|---|---|
| **Problème métier** | Qu'est-ce qui coûte du temps ou de l'argent aujourd'hui ? | L'analyste d'astreinte perd du temps à retrouver la bonne procédure parmi une quarantaine de runbooks dispersés et parfois périmés ; le mauvais choix retarde la réponse à l'incident. |
| **Utilisateur** | Qui se servira de l'outil, et dans quelle situation ? | L'analyste SOC d'astreinte, seul, la nuit, devant une alerte qui vient d'arriver. |
| **Décision éclairée** | Quelle décision l'outil aide-t-il à prendre ? | Quelle procédure appliquer maintenant, et à partir de quel critère escalader au niveau supérieur. |
| **Données et documents** | Sur quoi l'outil s'appuie-t-il ? | Runbooks d'incident, guides de traitement, historiques d'incidents anonymisés, matrice d'escalade. |
| **Coût d'une erreur** | Que se passe-t-il si l'outil se trompe ? | Mauvaise procédure appliquée, escalade tardive, incident non contenu. L'analyste perd la confiance dans l'outil et revient au téléphone. |
| **Garde-fou** | Qui vérifie avant que la réponse serve ? | L'analyste valide chaque procédure proposée avant de l'appliquer ; l'outil cite le document source et refuse de répondre si l'information manque. |
| **Mesure de réussite** | À quoi verra-t-on que cela marche ? | Temps de recherche d'une procédure ramené de 15 minutes à moins de 2 ; taux de réponses correctement sourcées supérieur à 90 % sur le jeu de test. |
| **Déploiement** | Où l'outil tournera-t-il, et qui le surveille ? | Service interne déployé sur le VPS, suivi hebdomadaire par l'équipe ; alerte si latence ou taux de refus anormal. |

---

## Le cas doit pouvoir se tromper de façon visible

Sinon il n'y a rien à évaluer ni à surveiller. Le jeu de test contient donc des questions
dont la réponse **n'est pas** dans le corpus : l'outil doit le dire.

## Ce qui n'est pas dans le périmètre

- La remédiation automatique : l'outil propose, l'analyste exécute.
- Les données réelles d'un client : corpus public, fictif ou anonymisé uniquement.
- Le remplacement du SIEM : l'outil s'interroge, il ne remplace pas la détection.
