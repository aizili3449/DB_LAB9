# Lab 9 : Programmation avancée & administration (MySQL & Python)

## Structure du projet
- `universite.sql` : Script SQL MySQL (sans commentaires) pour créer la base `universite` et ses tables.
- `db.py` : Connexion MySQL avec pool de connexions (`mysql-connector-python`).
- `models.py` : Modèles ORM SQLAlchemy (`Etudiant`, `Professeur`, `Cours`, `Enseignement`, `Inscription`, `Examen`).
- `cli.py` : Interface en ligne de commande (Click) pour gérer les cours (ajout, liste, modification, suppression).
- `backup.py` : Script Python d'automatisation de sauvegarde avec `mysqldump`.
- `screenshots/` : Dossier pour placer vos captures d'écran de MySQL Workbench (Performance Dashboard, User and Privileges).

## Installation et exécution

1. **Créer et activer l'environnement virtuel**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
   *(Sous Windows : `venv\Scripts\activate`)*

2. **Installer les dépendances**
   ```bash
   pip install mysql-connector-python sqlalchemy pymysql click
   ```

3. **Créer la base de données**
   Importer `universite.sql` dans MySQL (ou lancer `python models.py` après avoir créé la base `universite`).
   Penser à remplacer `VotreMdp` par votre mot de passe MySQL dans `db.py`, `models.py` et `backup.py`.

4. **Tester la connexion**
   ```bash
   python db.py
   ```

5. **Utiliser la CLI**
   ```bash
   python cli.py add-course "Programmation Python"
   python cli.py list-courses
   python cli.py update-course 1 "Python Avancé"
   python cli.py delete-course 1
   ```

6. **Lancer un backup**
   ```bash
   python backup.py
   ```
## screenshots :
![](screenshots/action.png)
![](screenshots/result1.png)
![](screenshots/result2.png)
![](screenshots/result3.png)
![](screenshots/result4.png)
![](screenshots/result5.png)
