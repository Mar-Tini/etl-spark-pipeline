## Pipeline ETL avec Apache Spark + Airflow + MinIO

Ce projet implémente un pipeline ETL simple basé sur Apache Spark, orchestré par Airflow et utilisant MinIO (S3) comme stockage.

### Pipeline ETL 
- Extract : lecture du fichier CSV avec Spark
- Transform : nettoyage et tranformation des données
- Load : stockage des données dans MinIO ( bucket + prefix )

---
##  Objectif du projet

Mettre en place un système capable de :

 - ingérer des données brutes (CSV, JSON, API, logs, etc.)
 - les nettoyer et transformer
 - produire des données prêtes pour analyse (data warehouse, Power BI, base SQL, etc.)

Transformer des données brutes en données exploitables pour l’analyse.

---
## Service utilsés

### Orchestration (Airflow)

Deux Dags  principales :

- **minio_file_sensor_dag** : surveille l’arrivée d’un fichier dans MinIO et déclenche le pipeline ETL.
- **minio_spark_etl_dag** : exécute le le job Spark (extract → transform → load).

### Airflow Webserver
- interface UI
- visualisation des DAGs
- monitoring des pipelines

### Airflow Scheduler
- déclenche les DAGs selon le planning
- surveille les dépendances

### Airflow Worker (Celery)

- exécute les tâches réellement

### Postgres
Stockes : 

 - DAGs exécutés
 - états des tasks (success / failed / running)
 - scheduling history
 - logs de runs
 - XCom (données entre tasks)
 - utilisateurs / roles 

### Redis (Broker Celery)

- file d’attente des tasks Airflow
- communication entre scheduler et workers

        Scheduler => Redis => Worker

### Spark Master

- reçoit les jobs Spark
- distribue le travail aux workers
---
        Airflow => Spark Master => Spark Worker(s)

### Spark Worker

- exécute réellement les transformations
- traite les partitions de données

### MinIO (Data Lake S3)
- stockage des données ETL

- data-lake/
    - raw/stock/         =>  données brutes
    - processed/stock/    => données nettoyées
    - curated/stock/      => données finales

---

## Résultat attendu

 - données propres et standardisées
 - stockage optimisé pour lecture rapide
 - structure adaptée aux analyses et dashboards
 - pipeline automatisé et reproductible

---

## Conclusion

Ce projet met en place une architecture moderne de data engineering basée sur :

 - ingestion de donnés multi-sources
 - traitement distribué avec Spark
 - stockage en data lake (MinIO)
 - orchestration avec Airflow   

