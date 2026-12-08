---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_SET_VISIBLE

```c
// 0x021F8A118EDEA533
void _UI_PROMPT_SET_VISIBLE(Prompt prompt, BOOL toggle);
```

Shows or hides a registered UI prompt on the HUD.

Tested in the game on build 1.0.2.1 from a script fiber: calling `_UI_PROMPT_SET_VISIBLE(prompt, TRUE)` after `_UI_PROMPT_END_REGISTRATION` displayed the standard prompt on the bottom-right HUD.

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.
* **toggle**: `true` to show the prompt, `false` to hide it.

## Examples
Show a registered prompt

```cpp
HUD::_UI_PROMPT_SET_VISIBLE(prompt, TRUE);
```

## Research
```json
{
 "rva": "0x0450C0F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0
}
```
