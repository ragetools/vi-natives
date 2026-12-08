---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_DELETE

```c
// 0xB2EC30A6FF121772
void _UI_PROMPT_DELETE(Prompt prompt);
```

Deletes a UI prompt, removing it from the HUD and invalidating its handle.

Tested in the game on build 1.0.2.1 from a script fiber: calling `_UI_PROMPT_DELETE(prompt)` on live handles (`75530`, `163843`, `194836`, `127243`) removed the prompt from the screen cleanly and immediately caused `_UI_PROMPT_IS_VALID(prompt)` to return `false`.

## Parameters
* **prompt**: Prompt handle to delete.

## Examples
Clean up a prompt when leaving the interaction area

```cpp
if (HUD::_UI_PROMPT_IS_VALID(prompt)) {
    HUD::_UI_PROMPT_DELETE(prompt);
}
```

## Research
```json
{
 "rva": "0x0450AE80",
 "calls": 494,
 "arg_cells": 1,
 "return_cells": 0
}
```
