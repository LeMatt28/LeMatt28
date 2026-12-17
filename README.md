<p align="center">
  <img src="assets/banner.svg" alt="Matteo Castronovo, DevSecOps et cybersécurité" width="100%">
</p>

<p align="center">
  <a href="mailto:matteo.castronovo@epitech.eu"><img src="https://img.shields.io/badge/Me_contacter-0ea5e9?style=for-the-badge&logo=maildotru&logoColor=white" alt="Me contacter"></a>
  <img src="https://img.shields.io/badge/Stage_%26_alternance-ouvert-10b981?style=for-the-badge" alt="Ouvert au stage et à l'alternance">
</p>

<br>

<p align="center"><img src="assets/separateur.svg" alt="" width="100%"></p>

## À propos

Je suis étudiant à **Epitech Marseille** et je me spécialise en **DevSecOps et cybersécurité**. J'aime comprendre comment une application se construit, comment elle s'attaque, et comment automatiser sa défense. Mes projets vont du pipeline CI/CD à l'outillage de pentest, en passant par la data science.

<br>

<p align="center"><img src="assets/separateur.svg" alt="" width="100%"></p>

## Expérience

- 🚩 **CTF de l'European Cyber Week (ECW)** à Rennes
- 🤝 **Bénévole au KCD Provence** (Kubernetes Community Days), 2026
- 🎤 **Exposant** sur de nombreux salons de cybersécurité
- 🧑‍🏫 **Responsable d'ateliers CTF pour des lycéens** (2 ateliers)

<br>

<p align="center"><img src="assets/separateur.svg" alt="" width="100%"></p>

## Boîte à outils

| Domaine | Outils |
|---|---|
| **Sécurité** | ![Burp Suite](https://img.shields.io/badge/Burp_Suite-FF6633?logo=burpsuite&logoColor=white) ![OWASP](https://img.shields.io/badge/OWASP-000000?logo=owasp&logoColor=white) ![hashcat](https://img.shields.io/badge/hashcat-334155) ![Exploit-DB](https://img.shields.io/badge/Exploit--DB-334155) ![Metasploit](https://img.shields.io/badge/Metasploit-2596CD?logo=metasploit&logoColor=white) ![Nuclei](https://img.shields.io/badge/Nuclei-334155) |
| **DevOps** | ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black) ![Tailscale](https://img.shields.io/badge/Tailscale-242424?logo=tailscale&logoColor=white) |
| **Développement** | ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black) ![Node.js](https://img.shields.io/badge/Node.js-5FA04E?logo=nodedotjs&logoColor=white) ![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white) |
| **Data** | ![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) |

<br>

<p align="center"><img src="assets/separateur.svg" alt="" width="100%"></p>

## Projets mis en avant

### ⏱️ [Chronolive](https://chronolive.eu), mon projet principal

Service en ligne qui transforme un planning de travail en calendrier synchronisé, mis à jour automatiquement. Je l'ai conçu et je l'exploite en production, avec un environnement de test séparé.

- **Sécurité** : données sensibles chiffrées, limitation de débit, sauvegardes chiffrées hors site
- **RGPD** : registre des traitements, droit à l'effacement, aucun cookie non essentiel

`FastAPI` `PostgreSQL` `React` `Docker` `nginx`

<br>

### 🛡️ [API sécurisée de bout en bout](https://github.com/LeMatt28/devsecops-api/tree/dev), mon projet DevSecOps

Je construis une API et toute la chaîne qui la protège, du code jusqu'au cloud.

| Étape | Contenu | État |
|---|---|---|
| **Application** | Node/Express, PostgreSQL, mots de passe hachés (bcrypt), authentification JWT, rôles | ✅ En place |
| **Conteneurs** | Docker (utilisateur non root) et Docker Compose | ✅ En place |
| **CI** | Tests automatiques des accès avec GitHub Actions | ✅ En place |
| **Analyse de sécurité** | Secrets, code, dépendances et images : gitleaks, Semgrep, Trivy | 🔜 À venir |
| **Cloud** | Infrastructure AWS décrite en Terraform, contrôlée par Checkov | 🔜 À venir |

`Node.js` `PostgreSQL` `Docker` `GitHub Actions` `AWS` `Terraform`

<br>

### 🎮 SquishyLand, responsable sécurité et DevSecOps

Projet de jeu mené avec un ami, où je suis responsable de la sécurité et du DevSecOps. Le dépôt est privé.

<br>

<p align="center"><img src="assets/separateur.svg" alt="" width="100%"></p>

<br>

## Autres projets

<table>
<tr>
<td width="50%" valign="top">

### 🔐 [gpu-distance](https://github.com/LeMatt28/gpu-distance)
Pilotage à distance d'un PC à carte graphique pour l'audit de mots de passe : réveil à la demande, SSH via Tailscale, interface terminal pour hashcat.

`Python` `Bash` `PowerShell`

</td>
<td width="50%" valign="top">

### 🔎 [recherche-exploit](https://github.com/LeMatt28/recherche-exploit)
Outil en terminal qui interroge cinq sources (Exploit-DB, Metasploit, Nuclei, CVE, PoC-in-GitHub) pendant un CTF ou un pentest.

`Python`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🧃 [Write-ups OWASP Juice Shop](https://github.com/LeMatt28/Projet_Cybersecurite_BACH_1)
Méthodologie, preuves et classement OWASP Top 10 de vulnérabilités exploitées sur une application volontairement vulnérable.

`Burp Suite` `OWASP`

</td>
<td width="50%" valign="top">

### 🚄 [TARDIS](https://github.com/LeMatt28/Tardis-AI)
Analyse et prédiction des retards de trains SNCF, avec tableau de bord interactif. Projet d'équipe.

`pandas` `scikit-learn` `Streamlit`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🛒 [NEXTBUY](https://github.com/LeMatt28/Nextbuy-AI)
Analyse du comportement d'achat e-commerce, segmentation et prédiction. Projet en binôme.

`Python` `Machine Learning`

</td>
</tr>
</table>

<br>

<p align="center"><img src="assets/separateur.svg" alt="" width="100%"></p>

## Statistiques

<p align="center">
  <img src="assets/stats.svg" alt="Statistiques GitHub et langages" width="100%">
</p>

<p align="center">
  <img src="assets/snake.svg" alt="Animation du graphe de contributions" width="100%">
</p>

<sub>Statistiques calculées sur l'ensemble de mes dépôts, privés et projets d'équipe compris. Animation régénérée chaque nuit par un <a href=".github/workflows/profil.yml">workflow GitHub Actions</a> aux actions épinglées par SHA.</sub>

<br>

<p align="center"><img src="assets/separateur.svg" alt="" width="100%"></p>

