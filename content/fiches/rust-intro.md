---
id: "rust-intro"
title: "Rust : Le Code qui Ne Crash Jamais"
description: "Le langage qui garantit la sécurité mémoire sans garbage collector. Ownership, borrowing, lifetimes — comprends pourquoi Rust remplace C++ dans les systèmes critiques."
category: "programming"
level: "advanced"
duration: "6h"
keywords:
  - "rust"
  - "mémoire"
  - "ownership"
  - "système"
  - "performance"
  - "sécurité"
  - "concurrence"
source: "T2DECODE"
---


## Pourquoi Rust Existe : L'Histoire d'un Bug à 1 Milliard $

# Le Bug qui a Changé l'Industrie

En 2014, Heartbleed. Une vulnérabilité dans OpenSSL (C) due à un **buffer overread** : le programme lisait de la mémoire au-delà de ce qu'il avait le droit. Résultat : les clés privées SSL de la moitié d'Internet exposées.

En 2017, WannaCry. En 2021, Log4Shell. À chaque fois, la même catégorie de bugs : **erreurs de gestion mémoire** — buffer overflow, use-after-free, null pointer dereference.

**70% des vulnérabilités critiques** chez Microsoft et Google sont des bugs mémoire. En C/C++, c'est inévitable. En Rust, c'est **impossible par design**.

---

## L'Ownership : La Règle Révolutionnaire

Rust a une règle simple que le compilateur vérifie à la compilation :

```
1. Chaque valeur a UN seul propriétaire (owner)
2. Quand le propriétaire sort de scope, la valeur est libérée
3. Il ne peut y avoir qu'un seul propriétaire à la fois
```

```rust
fn main() {
 let s1 = String::from("hello"); // s1 est propriétaire
 let s2 = s1; // L'ownership passe à s2

 // println!("{}", s1); // ERREUR DE COMPILATION !
 // s1 n'est plus valide. Rust empêche le use-after-move.
 println!("{}", s2); // OK
} // s2 est libéré ici. Automatiquement. Sans garbage collector.
```

---

## Borrowing : Emprunter Sans Posséder

```rust
fn longueur(s: &String) -> usize { // & = référence (emprunt)
 s.len()
} // s est rendu, la String originale n'est PAS libérée

fn main() {
 let s = String::from("tutodecode");
 let len = longueur(&s); // On passe une référence, pas l'ownership
 println!("'{}' a {} caractères", s, len); // s est encore valide !
}

// RÈGLES DES RÉFÉRENCES (garantit la sécurité sans GC) :
// À tout moment, SOIT :
// → N références immuables (&T) — lecture seule, plusieurs OK
// → 1 référence mutable (&mut T) — écriture, exclusif
// Jamais les deux simultanément → impossible d'avoir des data races !
```

---

## Rust vs Les Autres

```
 Vitesse Sécurité mémoire GC Concurrence sûre
C 
C++ 
Java (partiel)
Python (GIL)
Rust 

Rust = Performance de C + Sécurité de Python + Concurrence sans données corrompues
```
