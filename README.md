# Langage de Programmation E#

E# est un langage de programmation moderne conçu pour être **puissant comme le C++**, **rapide à développer comme Python**, et **robuste comme Rust**. Il utilise une syntaxe élégante et s'exécute sur le moteur Python en arrière-plan via une transpilation intelligente.

## Caractéristiques principales

- **Syntaxe Performante** : Inspirée de Rust et C++ (`fn`, `let`, `mut`).
- **Exécution Python** : Profite de l'écosystème et de la rapidité de développement de Python.
- **Bibliothèque Standard Massive** : Plus de 200 modules intégrés couvrant le réseau, le matériel, l'IA, et plus encore.
- **Gestion du Matériel** : Accès direct aux informations système et aux périphériques.
- **Contrôle à Distance** : Modules natifs pour l'exécution de commandes et la gestion réseau.

## Installation

Assurez-vous d'avoir Python 3 installé. Clonez le répertoire et générez la bibliothèque standard :

```bash
python3 generate_stdlib.py
```

## Utilisation

Pour exécuter un fichier E# (`.es`) :

```bash
python3 main.py examples/test.es
```

## Syntaxe de base

### Fonctions et Variables
```rust
fn calculer() {
    let x = 10;
    print(x * x);
}
```

### Imports
```rust
import network
use device.info

fn main() {
    print(info());
}
```

## Modules inclus (200+)
- `network` : Gestion des sockets et IP.
- `device` : Informations matériel et CPU.
- `remote` : Contrôle à distance et SSH.
- `fs` : Système de fichiers avancé.
- `web_*`, `ai_*`, `crypto_*` : 190+ modules spécialisés.
