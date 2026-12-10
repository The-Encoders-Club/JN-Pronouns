<div align="center">

# 🐱 JN-Pronouns

**Let Natsuki talk to you the way you are.**

Natsuki asks how she should talk about you, and the translated dialogue changes to match: masculine, feminine or neutral.

💬 A new conversation · 🔁 Change it anytime · 🌎 Spanish translation

</div>

> [!NOTE]
> JN-Pronouns is made for **translations** of Just Natsuki in languages with gendered words. The original English dialogue does not change. Spanish is supported for now.

> [!CAUTION]
> This is an unofficial submod made by The Encoders Club. It is not part of Just Natsuki and it does not change any file of the game: everything it needs is inside the `Pronouns` folder, and deleting that folder removes it completely.

## 📖 About

In many languages, words change with the gender of the person you are talking to. In Spanish, "welcome" is *bienvenido*, *bienvenida* or *bienvenide*. Just Natsuki never asks, so the translation uses the masculine form for everyone.

JN-Pronouns adds the question. Natsuki admits she had been assuming, asks you, and from then on talks to you the way you answered.

Until you answer, or without the submod, everything stays as it was.

## ✨ Features

* 💬 **Natsuki asks:** half an hour after the first time you opened the game, while she is idle. If you have been playing longer, she asks soon after you install the submod.
* 🗣️ **Your answer:** a guy, a girl, neither one, or transgender, where you then choose how she should talk about you.
* 💗 **Her way of saying it:** the end of the conversation changes with your affinity.
* 🔁 **Change it anytime:** from **Talk > You > Could you use different pronouns for me?**
* 🌎 **Spanish translation** included.

> [!TIP]
> No affinity is needed: Natsuki asks everyone.

## 📋 Requirements

* Just Natsuki 1.3.5.
* A translation with the pronoun system. The Spanish translation of The Encoders Club has it.

## 📥 Install

1. 📦 Download this repository as a zip (**Code > Download ZIP**).
2. 📂 Unzip it and copy the `Pronouns` folder into `game/submods/` of Just Natsuki.
3. ▶️ Open the game with the language set to Spanish. The submod starts on its own, there is nothing to set up.

To remove it, delete the `Pronouns` folder.

## 🌎 For translators

To add another language:

1. 🧩 Your translation of Just Natsuki needs the words that change with gender, and a `jn_set_player_gender("M" | "F" | "X")` function that sets them. It must do nothing unless `jn_pronouns_enabled` is `True`. See `game/tl/spanish/zz_spanish.rpy` in the Spanish translation.
2. 📁 Copy `Pronouns/tl/spanish` to `Pronouns/tl/<your language>` and translate it.
3. ✏️ In your copy, change every `translate spanish` to your language, including the name added to `LANGUAGES`:

```renpy
init 1 python in jn_pronouns:
    LANGUAGES.add("<your language>")
```

## 🙏 Credits

* The Just Natsuki team, for the game.
* The Encoders Club, for making and hosting this submod.

## 📜 License

JN-Pronouns is free software, released under the GNU General Public License v3.0. You can use it, study it, change it and share it under the terms of that license. The full text is in the [LICENSE](LICENSE) file.

<div align="center">

<img src="https://img.shields.io/badge/Engine-Ren'Py_6.99-ff6699?style=flat-square" alt="Engine: Ren'Py 6.99">
<img src="https://img.shields.io/badge/Type-Submod-bb5599?style=flat-square" alt="Type: Submod">
<img src="https://img.shields.io/badge/License-GPL--3.0-blue?style=flat-square&logo=github" alt="License: GPL-3.0">

</div>
