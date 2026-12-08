---
ns: HUD
confidence: verified-medium
---
## UI_PROMPT_SET_TEXT

```c
// 0x62CFE87AB90C8339
void UI_PROMPT_SET_TEXT(int prompt, int labelHash);
```

Sets the displayed text of a UI prompt from a localized string label hash.

Tested in the game on build 1.0.2.1 from a script fiber: passing `0xAD12E456` (`"Interphone"`) rendered that label on the bottom-right prompt when paired with `_UI_PROMPT_SET_CONTROL_ACTION(prompt, 0xE6360A8E)` and `_UI_PROMPT_SET_STANDARD_MODE(prompt, 0)`.

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.
* **labelHash**: 32-bit localized text label hash from the game's string table (for example `0xAD12E456`).

## Examples
Assign a localized label hash to a prompt

```cpp
HUD::UI_PROMPT_SET_TEXT(prompt, 0xAD12E456);
```

## Research
```json
{
 "rva": "0x0450BFB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(prompt, text hash): 140508ec0 -> 1422db6c0 builds the prompt's string at +0xb50 from the hash, marks it dirty and refreshes (14050ac40); native.ysc calls it straight after SET_CONTROL_ACTION with the builder's label argument; RDR2 name, last before SET_TRANSPORT_MODE"
}
```
