---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_SET_ENABLED

```c
// 0xC59CF2DE75F04B2F
void _UI_PROMPT_SET_ENABLED(Prompt prompt, BOOL toggle);
```

Enables or disables input handling for a registered UI prompt. Can be read back with `_UI_PROMPT_IS_PROMPT_ENABLED`.

Tested in the game on build 1.0.2.1 from a script fiber: calling `_UI_PROMPT_SET_ENABLED(prompt, TRUE)` after `_UI_PROMPT_END_REGISTRATION` set `_UI_PROMPT_IS_PROMPT_ENABLED(prompt)` to `true` and allowed the prompt to fire `_UI_PROMPT_IS_JUST_PRESSED`.

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.
* **toggle**: `true` to enable the prompt, `false` to disable it.

## Examples
Enable and show a registered prompt

```cpp
HUD::_UI_PROMPT_SET_ENABLED(prompt, TRUE);
HUD::_UI_PROMPT_SET_VISIBLE(prompt, TRUE);
```

## Research
```json
{
 "rva": "0x0450B8E0",
 "calls": 36,
 "arg_cells": 2,
 "return_cells": 0
}
```
