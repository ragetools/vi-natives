---
ns: HUD
aliases: ["_UI_PROMPT_IS_ENABLED"]
confidence: verified-medium
---
## _UI_PROMPT_IS_PROMPT_ENABLED

```c
// 0x4A7480D7F2FF1220
BOOL _UI_PROMPT_IS_PROMPT_ENABLED(Prompt prompt);
```

Returns true if the given UI prompt is currently enabled via `_UI_PROMPT_SET_ENABLED`.

Tested in the game on build 1.0.2.1 from a script fiber: returned `true` immediately after `_UI_PROMPT_SET_ENABLED(prompt, TRUE)` across all registered prompt variants.

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.

## Return value
`true` if the prompt is enabled, `false` otherwise.

## Examples
Check whether a prompt is enabled

```cpp
if (HUD::_UI_PROMPT_IS_VALID(prompt) && HUD::_UI_PROMPT_IS_PROMPT_ENABLED(prompt)) {
    // prompt is active
}
```

## Research
```json
{
 "rva": "0x0450B0A0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(prompt) -> bool: returns bit 0 of prompt +0xc0, the bit _UI_PROMPT_SET_ENABLED writes (14450c770 -> 140508870, bit index 0 of the +0xc0 bitset); UI_PROMPT_IS_ENABLED would not sort between IS_PRESSED and IS_VALID, hence the extra word [RDR2 same native: _UI_PROMPT_IS_ENABLED] [RDR2 same native: _UI_PROMPT_IS_ENABLED] "
}
```
