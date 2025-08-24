# 🎮 LifeTracker – Minecraft Health to Discord

LifeTracker permet d’afficher en **activité Discord** la vie de ton personnage Minecraft en temps réel.  
Il fonctionne en lisant directement l’écran de jeu (HUD des cœurs) et en envoyant l’info via Discord Rich Presence.

---

## ⚙️ Prérequis

Pour que LifeTracker fonctionne correctement, il faut respecter ces paramètres obligatoires :

1. **Minecraft en plein écran ou borderless** (pas en mode fenêtré).
2. Résolution de l’écran : **1920x1080p**.
3. Avoir installé et activé le **pack de texture** `LifeTrackerPack.zip` (fourni).
4. Activer les **activités Discord** (dans Paramètres Discord > Cnofidentialité des activités > Partage tes activités détéctées avec les autres).

---

## 🚀 Utilisation

1. Place le fichier `LifeTrackerPack.zip` dans ton dossier de ressources Minecraft et active-le en jeu.  
2. Lance `Start.bat`.  
   - Si c’est la première fois, le script installe automatiquement les librairies nécessaires.  
3. Réponds aux questions si tu veux modifier les couleurs des cœurs (sinon garde les valeurs par défaut).  
4. Profite ! Ta vie Minecraft apparaît dans ton statut Discord 🎉  

---

## 🔍 Fonctionnement

1. Le programme prend régulièrement un **screenshot de l’écran**.  
2. Il lit la **couleur des pixels correspondant aux cœurs** du HUD.  
3. Il compte combien de cœurs sont pleins, à moitié ou vides.  
4. Il met à jour ton **statut Discord** avec la valeur trouvée.  

---

## 🛠️ Dépendances

Les librairies Python utilisées sont :
- `pyautogui` → capture d’écran et lecture des pixels.  
- `pypresence` → envoi des infos vers Discord.  
- `Pillow` → gestion d’images pour `pyautogui`.  

Toutes ces dépendances sont installées automatiquement par `Start.bat`.  

---

## 📌 Remarques

- Si le script ne détecte pas ta vie correctement, vérifie que tu es bien en **1080p** et avec le **pack de texture fourni**.  
- Si Discord n’affiche pas l’activité, assure-toi que **Rich Presence est activé** dans tes paramètres.  
