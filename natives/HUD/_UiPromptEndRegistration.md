---
ns: HUD
aliases: ["_UI_PROMPT_REGISTER_END"]
confidence: verified-medium
---
## _UI_PROMPT_END_REGISTRATION

```c
// 0x5DD527460855D969
void _UI_PROMPT_END_REGISTRATION(Prompt prompt);
```

Finalizes registration of a UI prompt created with `_UI_PROMPT_REGISTER_BEGIN` and registers it with the UI prompt manager. Call `_UI_PROMPT_SET_ENABLED` and `_UI_PROMPT_SET_VISIBLE` afterwards to display it.

Tested in the game on build 1.0.2.1 from a script fiber: completed cleanly on every registered prompt (`_UI_PROMPT_IS_VALID` remained `true`) and activated standard prompts on the bottom-right HUD.

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.

## Examples
Finalize a newly configured prompt

```cpp
HUD::_UI_PROMPT_END_REGISTRATION(prompt);
HUD::_UI_PROMPT_SET_ENABLED(prompt, TRUE);
HUD::_UI_PROMPT_SET_VISIBLE(prompt, TRUE);
```

## Research
```json
{
 "rva": "0x0450AED0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(prompt): 1429e8d30 resolves the prompt (class 0x658af017), 14050a080 appends it to manager DAT_149e25800 list +0x128 unless +0xc7c bit 3; the last call of native.ysc's prompt builder after _UI_PROMPT_REGISTER_BEGIN and every setter (RDR2 REGISTER_END's role); REGISTER_END does not sort between DELETE and HAS_HOLD_MODE"
}
```
