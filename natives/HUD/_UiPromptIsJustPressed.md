---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_IS_JUST_PRESSED

```c
// 0xE2C0533AD878339E
BOOL _UI_PROMPT_IS_JUST_PRESSED(Prompt prompt);
```

Returns true on the frame the player presses the input bound to a standard-mode UI prompt.

Tested in the game on build 1.0.2.1 from a script fiber: with a standard prompt configured using `_UI_PROMPT_SET_CONTROL_ACTION(prompt, 0xE6360A8E)` (`joaat("input_pickup")`) and `_UI_PROMPT_SET_STANDARD_MODE(prompt, 0)`, returned `false` while idle and `true` when the player pressed the bound input — both as a global prompt and when attached to a live NPC via `_UI_PROMPT_CONTEXT_SET_ENTITY`.

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.

## Return value
`true` on the frame the prompt was pressed, `false` otherwise.

## Examples
Poll for a prompt press each tick

```cpp
if (HUD::_UI_PROMPT_IS_JUST_PRESSED(prompt)) {
    // handle interaction
}
```

## Research
```json
{
 "rva": "0x0450AFE0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1
}
```
