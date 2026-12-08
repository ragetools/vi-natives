---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_SET_STANDARD_MODE

```c
// 0x66888BE43399A986
void _UI_PROMPT_SET_STANDARD_MODE(Prompt prompt, int p1);
```

Configures a UI prompt as a standard single-press button prompt (checked with `_UI_PROMPT_IS_JUST_PRESSED`).

Tested in the game on build 1.0.2.1 from a script fiber: calling `_UI_PROMPT_SET_STANDARD_MODE(prompt, 0)` with `controlAction = 0xE6360A8E` (`joaat("input_pickup")`), `UI_PROMPT_SET_TEXT(prompt, 0xAD12E456)`, priority `3000`, transport mode `0`, and type `9` rendered the native bottom-right prompt on screen and fired `_UI_PROMPT_IS_JUST_PRESSED(prompt) == true` when pressed (both as a global prompt and attached to an NPC via `_UI_PROMPT_CONTEXT_SET_ENTITY`).

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.
* **p1**: Mode flag/parameter (`0` works for standard press prompts).

## Examples
Configure a standard press prompt

```cpp
HUD::_UI_PROMPT_SET_STANDARD_MODE(prompt, 0);
```

## Research
```json
{
 "rva": "0x0450BEC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0
}
```
