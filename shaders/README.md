# Hungarian shader menus

Iris reads a shader's menu texts only from the shader's own `shaders/lang` folder, so these can't go into the
resource pack; each file is meant for the shader's developer (or, for Mellow v3.5 Fix, our own release).

| Folder | Made from | Texts | Goes to |
|---|---|---|---|
| euphoria-patches | Euphoria Patches 1.11.2 en_US.lang (= langFiles main, 22 Nov) | 2,376 | SpacEagle17, Crowdin project EuphoriaPatchesShader |
| complementary | Complementary Reimagined/Unbound r5.10 en_US.lang (855 texts shared with EP) | 865 | EminGT |
| bliss | Bliss unstable 8132c57 en_us.lang | 991 | X0nk/Bliss-Shader (pull request) |
| eclipse | Eclipse unstable e89e6c6 en_us.lang (417 texts shared with Bliss) | 1,118 | Merlin1809/Eclipse-Shader (pull request) |
| mellow | Mellow 3.5 en_US.lang | 325 | in Mellow v3.5 Fix v3.5-fix2; TheCMK (Codeberg) |

Each file keeps the English file's lines and order; only the values are translated. Words: WORDS.md;
rules for helpers: tools/TERMS.md and tools/SHADER_RULES.md; check: `python3 -I tools/check_shader.py <batch>`.
Translated 27 Nov 2026 (Fable helpers, reviewed); not yet checked in game.
